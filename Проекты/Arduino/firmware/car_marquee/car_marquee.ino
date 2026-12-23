/*
 * CAR 3-750S — бегущая строка на ESP32-C3 Super Mini
 * Обновлено: 2026-12-23
 *
 * V1.32: календарь через раз после даты, не по таймеру 10 минут.
 * V1.31: календарь на табло раз в 10 минут, и без планов, и в день праздника.
 * V1.30: сначала время+климат, потом дата, потом календарь. /remind только сохраняет строку.
 * V1.29: напоминание календаря бегущей строкой, запрос /remind.
 * V1.28: IP целиком на табло узкими цифрами, без бегущей строки.
 * V1.27: табло живое при Wi‑Fi; IP крутится до NTP, потом уже точное время.
 * V1.26: STA — скан AiNET/GARAGE, садится на более сильную сеть.
 * V1.25: цифры даты 4×7, день недели по-прежнему 5×7.
 * V1.24: цифры климата и нолик градуса ниже на 1 пиксель.
 * V1.23: цифры температуры и влажности 3×5, дата остаётся 3×7.
 * V1.22: влажность у правого края, после температуры маленький нолик сверху.
 * V1.21: на табло влажность без знака процента.
 * V1.20: повтор опроса DHT11 каждые 2 с, пока нет данных; причина на вебе.
 * V1.19: время смены экранов задаётся с веб-панели.
 * V1.18: компактная дата ДД.ММ.ГГ и день недели двумя буквами.
 * V1.17: от мигающих точек времени зазор 2 пикселя.
 * V1.16: на экране времени рядом узкие температура и влажность.
 * V1.15: между знаками времени зазор 1 пиксель.
 * V1.14: NTP pool.ntp.org, пояс MSK, телефон не сбивает интернет-время.
 * V1.13: знак C у температуры сдвинут вправо на 2 пикселя.
 * V1.12: STA AiNET/GARAGE, NTP, DHT раз в 10 с, IP бегущей 2 раза при старте.
 * V1.11: время ЧЧ:ММ слева, двоеточие мигает раз в секунду, температура рядом.
 * V1.10: время на месте 15 с, затем дата 2 с, затем климат 3 с.
 * V1.9: DHT11 — длиннее таймауты ESP32-C3, повтор опроса, лог шага ошибки.
 * V1.8: DHT11 на GPIO2, климат на табло и в вебе.
 * V1.7: время и дата не бегут — 5 с время, 2 с дата, смена на месте.
 * V1.6: дата как время, вид ДД:ММ:ГГ (22:12:26).
 * Веб — яркость 1…10; галочки текст / время / дата / климат; часы с телефона.
 * Через shifter: DATA+CLK+LAT+Q1…Q5. Q6/Q7 пока напрямую (нужен 3-й shifter).
 * STC10 держать в RESET (JP5 RST→GND).
 */

#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>
#include <Preferences.h>
#include <sys/time.h>
#include <time.h>

static const char *AP_SSID = "CAR-MARQUEE";
static const char *AP_PASS = "marquee12";
static const char *STA_SSID1 = "AiNET";
static const char *STA_SSID2 = "GARAGE";
static const char *STA_PASS = "Mishock_y921oe";

static const int PIN_DATA = 10;
static const int PIN_CLK = 20;
static const int PIN_LAT = 21;
static const int PIN_DHT = 2;
static const int PIN_ROW[7] = {0, 1, 3, 4, 5, 6, 7};

static const uint8_t COLS = 50;
static const uint8_t COL_OFFSET = 6;
static const uint8_t ROWS = 7;

static uint8_t fb[ROWS][COLS];
static char msg[161] = "HELLO CAR 3-750S  ESP32-C3";
static char show[241];
static uint16_t scroll;
static uint16_t text_w;
static uint32_t last_scroll_ms;
static uint16_t scroll_ms = 80;
static uint16_t hold_us = 500;
static uint16_t blank_us = 80;
static uint8_t brightness = 8;
static uint32_t blank_until_ms;
static uint8_t force_blank;
static uint8_t show_txt = 1;
static uint8_t show_time = 0;
static uint8_t show_date = 0;
static uint8_t show_dht = 1;
static uint8_t time_ok = 0;
static int16_t tz_min = 180;
static int last_sec = -1;
static uint8_t td_phase = 1; /* 0 текст, 1 время, 2 дата, 3 климат */
static uint8_t td_passes = 0;
static uint32_t td_phase_ms = 0;
static uint8_t show_pitch = 6;
static uint8_t time_layout = 0;
static uint8_t climate_combo = 0;
static uint8_t date_layout = 0;
static uint8_t hold_txt_s = 5;
static uint8_t hold_time_s = 20;
static uint8_t hold_date_s = 4;
static uint8_t hold_hum_s = 3;
static uint8_t dht_ok = 0;
static int16_t dht_t = 0;
static int16_t dht_h = 0;
static uint32_t dht_last_ms = 0;
static uint8_t wifi_sta = 0;
static uint8_t boot_scroll = 0;
static uint8_t boot_passes = 0;
static uint8_t boot_ip_hold = 0;
static uint8_t ip_layout = 0;
static uint32_t boot_ip_ms = 0;
static uint8_t remind_on = 0;
static uint8_t remind_passes = 0;
static uint8_t remind_pending = 0;
static char remind[161];
static uint8_t date_shows = 0;
static uint32_t ntp_last_ms = 0;
static uint8_t ntp_synced = 0;
static char ip_txt[20] = "0.0.0.0";

static WebServer http(80);
static Preferences prefs;

static void build_show(void);
static void scan_once(void);
static void render_show(void);
static uint16_t measure_text(const char *s);

static void panel_status(const char *txt)
{
    strncpy(show, txt, sizeof(show) - 1);
    show[sizeof(show) - 1] = 0;
    time_layout = 0;
    climate_combo = 0;
    date_layout = 0;
    ip_layout = 0;
    show_pitch = 6;
    text_w = measure_text(show);
    scroll = 0;
    render_show();
}

static void panel_pump(uint32_t ms)
{
    uint32_t t0 = millis();
    do {
        scan_once();
    } while ((millis() - t0) < ms);
}

/* 5x7, бит 0x10 = левый столбец. Индекс: ASCII 32..90 + кириллица отдельно. */
static const uint8_t FONT_ASCII[][7] = {
    {0, 0, 0, 0, 0, 0, 0},             /* space */
    {4, 4, 4, 4, 4, 0, 4},             /* ! */
    {10, 10, 0, 0, 0, 0, 0},           /* " */
    {10, 31, 10, 31, 10, 0, 0},        /* # */
    {4, 15, 20, 14, 5, 30, 4},         /* $ */
    {25, 26, 2, 4, 8, 11, 19},         /* % */
    {8, 20, 20, 8, 21, 18, 13},        /* & */
    {4, 4, 0, 0, 0, 0, 0},             /* ' */
    {2, 4, 8, 8, 8, 4, 2},             /* ( */
    {8, 4, 2, 2, 2, 4, 8},             /* ) */
    {0, 4, 21, 14, 21, 4, 0},          /* * */
    {0, 4, 4, 31, 4, 4, 0},            /* + */
    {0, 0, 0, 0, 0, 4, 8},             /* , */
    {0, 0, 0, 31, 0, 0, 0},            /* - */
    {0, 0, 0, 0, 0, 0, 4},             /* . */
    {1, 2, 2, 4, 8, 8, 16},            /* / */
    {14, 17, 19, 21, 25, 17, 14},      /* 0 */
    {4, 12, 4, 4, 4, 4, 14},           /* 1 */
    {14, 17, 1, 2, 4, 8, 31},          /* 2 */
    {30, 1, 1, 14, 1, 1, 30},          /* 3 */
    {2, 6, 10, 18, 31, 2, 2},          /* 4 */
    {31, 16, 16, 30, 1, 1, 30},        /* 5 */
    {14, 16, 16, 30, 17, 17, 14},      /* 6 */
    {31, 1, 2, 4, 8, 8, 8},            /* 7 */
    {14, 17, 17, 14, 17, 17, 14},      /* 8 */
    {14, 17, 17, 15, 1, 1, 14},        /* 9 */
    {0, 4, 0, 0, 0, 4, 0},             /* : */
    {0, 4, 0, 0, 0, 4, 8},             /* ; */
    {2, 4, 8, 16, 8, 4, 2},            /* < */
    {0, 0, 31, 0, 31, 0, 0},           /* = */
    {8, 4, 2, 1, 2, 4, 8},             /* > */
    {14, 17, 1, 2, 4, 0, 4},           /* ? */
    {14, 17, 23, 21, 23, 16, 14},      /* @ */
    {14, 17, 17, 31, 17, 17, 17},      /* A */
    {30, 17, 17, 30, 17, 17, 30},      /* B */
    {14, 17, 16, 16, 16, 17, 14},      /* C */
    {30, 17, 17, 17, 17, 17, 30},      /* D */
    {31, 16, 16, 30, 16, 16, 31},      /* E */
    {31, 16, 16, 30, 16, 16, 16},      /* F */
    {14, 17, 16, 23, 17, 17, 14},      /* G */
    {17, 17, 17, 31, 17, 17, 17},      /* H */
    {14, 4, 4, 4, 4, 4, 14},           /* I */
    {1, 1, 1, 1, 17, 17, 14},          /* J */
    {17, 18, 20, 24, 20, 18, 17},      /* K */
    {16, 16, 16, 16, 16, 16, 31},      /* L */
    {17, 27, 21, 21, 17, 17, 17},      /* M */
    {17, 25, 21, 19, 17, 17, 17},      /* N */
    {14, 17, 17, 17, 17, 17, 14},      /* O */
    {30, 17, 17, 30, 16, 16, 16},      /* P */
    {14, 17, 17, 17, 21, 18, 13},      /* Q */
    {30, 17, 17, 30, 20, 18, 17},      /* R */
    {14, 17, 16, 14, 1, 17, 14},       /* S */
    {31, 4, 4, 4, 4, 4, 4},            /* T */
    {17, 17, 17, 17, 17, 17, 14},      /* U */
    {17, 17, 17, 17, 17, 10, 4},       /* V */
    {17, 17, 17, 21, 21, 21, 10},      /* W */
    {17, 17, 10, 4, 10, 17, 17},       /* X */
    {17, 17, 10, 4, 4, 4, 4},          /* Y */
    {31, 1, 2, 4, 8, 16, 31},          /* Z */
};

/* А..Я (без Ё), 32 глифа */
static const uint8_t FONT_RU[][7] = {
    {14, 17, 17, 31, 17, 17, 17}, /* А */
    {31, 16, 16, 30, 17, 17, 30}, /* Б */
    {30, 17, 17, 30, 17, 17, 30}, /* В */
    {31, 16, 16, 16, 16, 16, 16}, /* Г */
    {6, 10, 10, 10, 10, 31, 17},  /* Д */
    {31, 16, 16, 30, 16, 16, 31}, /* Е */
    {21, 21, 14, 4, 14, 21, 21},  /* Ж */
    {14, 17, 1, 6, 1, 17, 14},    /* З */
    {17, 19, 21, 21, 25, 17, 17}, /* И */
    {10, 17, 19, 21, 25, 17, 17}, /* Й */
    {17, 18, 20, 24, 20, 18, 17}, /* К */
    {7, 9, 9, 9, 9, 9, 17},       /* Л */
    {17, 27, 21, 21, 17, 17, 17}, /* М */
    {17, 17, 17, 31, 17, 17, 17}, /* Н */
    {14, 17, 17, 17, 17, 17, 14}, /* О */
    {31, 17, 17, 17, 17, 17, 17}, /* П */
    {30, 17, 17, 30, 16, 16, 16}, /* Р */
    {14, 17, 16, 16, 16, 17, 14}, /* С */
    {31, 4, 4, 4, 4, 4, 4},       /* Т */
    {17, 17, 17, 15, 1, 17, 14},  /* У */
    {4, 14, 21, 21, 14, 4, 4},    /* Ф */
    {17, 17, 10, 4, 10, 17, 17},  /* Х */
    {18, 18, 18, 18, 18, 18, 31}, /* Ц */
    {17, 17, 17, 15, 1, 1, 1},    /* Ч */
    {21, 21, 21, 21, 21, 21, 31}, /* Ш */
    {21, 21, 21, 21, 21, 31, 1},  /* Щ */
    {24, 8, 8, 14, 9, 9, 14},     /* Ъ */
    {17, 17, 17, 25, 21, 21, 25}, /* Ы */
    {16, 16, 16, 30, 17, 17, 30}, /* Ь */
    {14, 17, 1, 7, 1, 17, 14},    /* Э */
    {18, 21, 21, 29, 21, 21, 18}, /* Ю */
    {15, 17, 17, 15, 5, 9, 17},   /* Я */
};

static const uint8_t FONT_YO[7] = {10, 31, 16, 30, 16, 16, 31}; /* Ё */

static void rows_off(void)
{
    for (uint8_t r = 0; r < ROWS; r++)
        digitalWrite(PIN_ROW[r], HIGH);
}

static void shift_byte(uint8_t v)
{
    for (uint8_t i = 0; i < 8; i++) {
        digitalWrite(PIN_CLK, LOW);
        digitalWrite(PIN_DATA, (v & 0x80) ? HIGH : LOW);
        delayMicroseconds(2);
        digitalWrite(PIN_CLK, HIGH);
        delayMicroseconds(2);
        v <<= 1;
    }
    digitalWrite(PIN_CLK, LOW);
}

static void shift_all(uint8_t v)
{
    digitalWrite(PIN_LAT, LOW);
    for (uint8_t b = 0; b < 7; b++)
        shift_byte(v);
    digitalWrite(PIN_LAT, HIGH);
    delayMicroseconds(2);
    digitalWrite(PIN_LAT, LOW);
}

static void panel_blank(void)
{
    rows_off();
    shift_all(0xFF);
}

static void scan_once(void)
{
    for (uint8_t r = 0; r < ROWS; r++) {
        uint8_t pack[7];
        rows_off();
        for (uint8_t b = 0; b < 7; b++)
            pack[b] = 0xFF;
        for (uint8_t x = 0; x < COLS; x++) {
            if (!fb[r][x])
                continue;
            uint8_t col = (uint8_t)(x + COL_OFFSET);
            pack[col >> 3] &= (uint8_t)~(0x80 >> (col & 7));
        }
        digitalWrite(PIN_LAT, LOW);
        for (uint8_t b = 0; b < 7; b++)
            shift_byte(pack[b]);
        digitalWrite(PIN_LAT, HIGH);
        delayMicroseconds(2);
        digitalWrite(PIN_LAT, LOW);
        digitalWrite(PIN_ROW[r], LOW);
        delayMicroseconds(hold_us);
        rows_off();
        if (blank_us)
            delayMicroseconds(blank_us);
    }
    rows_off();
}

static void apply_brightness(uint8_t v)
{
    if (v < 1)
        v = 1;
    if (v > 10)
        v = 10;
    brightness = v;
    hold_us = (uint16_t)(60 + (uint16_t)v * 70);
    blank_us = (uint16_t)((10 - v) * 50);
}

static const uint8_t *glyph_ascii(char c)
{
    if (c >= 'a' && c <= 'z')
        c = (char)(c - 32);
    if (c >= 32 && c <= 90)
        return FONT_ASCII[c - 32];
    return FONT_ASCII['?' - 32];
}

/* UTF-8 → глиф; возвращает число байт символа */
static uint8_t glyph_utf8(const char *s, const uint8_t **g)
{
    uint8_t c = (uint8_t)s[0];
    if (c < 0x80) {
        *g = glyph_ascii((char)c);
        return 1;
    }
    if (c == 0xD0 && s[1]) {
        uint8_t d = (uint8_t)s[1];
        if (d == 0x81) {
            *g = FONT_YO;
            return 2;
        }
        if (d >= 0x90 && d <= 0xBF) {
            *g = FONT_RU[d - 0x90];
            return 2;
        }
    }
    if (c == 0xD1 && s[1]) {
        uint8_t d = (uint8_t)s[1];
        if (d == 0x91) {
            *g = FONT_YO;
            return 2;
        }
        if (d >= 0x80 && d <= 0x8F) {
            *g = FONT_RU[d - 0x80];
            return 2;
        }
    }
    *g = FONT_ASCII['?' - 32];
    return (c >= 0xE0) ? 3 : 2;
}

/* C сразу после цифры температуры — «значок градуса», сдвиг вправо на 2 точки. */
static const uint8_t TEMP_C_SHIFT = 2;
static const uint8_t TIME_GAP = 1;

/* Время ЧЧ:ММ: глиф 5 + зазор 1. После минут пробел 4, иначе C у края обрежется. */
static uint8_t glyph_advance(uint8_t idx)
{
    if (time_layout && idx < 5)
        return (uint8_t)(idx < 4 ? (5 + TIME_GAP) : 4);
    return show_pitch;
}

static uint8_t celsius_after_digit(char prev, char cur)
{
    uint8_t digit = (uint8_t)((prev >= '0' && prev <= '9') || prev == '-');
    uint8_t cels = (uint8_t)(cur == 'C' || cur == 'c');
    return (uint8_t)(digit && cels);
}

static uint16_t measure_text(const char *s)
{
    uint16_t w = 0;
    char prev = 0;
    uint8_t idx = 0;
    while (*s) {
        const uint8_t *g;
        uint8_t n = glyph_utf8(s, &g);
        char cur = (n == 1) ? s[0] : 0;
        if (celsius_after_digit(prev, cur))
            w = (uint16_t)(w + TEMP_C_SHIFT);
        s += n;
        w = (uint16_t)(w + glyph_advance(idx));
        prev = cur;
        idx++;
    }
    return w;
}

static void clear_fb(void)
{
    memset(fb, 0, sizeof(fb));
}

static void blit_glyph(int16_t x0, const uint8_t *g)
{
    for (uint8_t y = 0; y < 7; y++) {
        uint8_t v = g[y];
        for (uint8_t c = 0; c < 5; c++) {
            int16_t x = (int16_t)(x0 + c);
            if (x >= 0 && x < COLS && (v & 0x10))
                fb[y][x] = 1;
            v <<= 1;
        }
    }
}

/* Узкие 3×7 цифры климата: время остаётся крупным, влажность влезает без каши. */
static const uint8_t FONT_N3[][7] = {
    {7, 5, 5, 5, 5, 5, 7}, /* 0 */
    {2, 6, 2, 2, 2, 2, 7}, /* 1 */
    {7, 1, 1, 7, 4, 4, 7}, /* 2 */
    {7, 1, 1, 7, 1, 1, 7}, /* 3 */
    {5, 5, 5, 7, 1, 1, 1}, /* 4 */
    {7, 4, 4, 7, 1, 1, 7}, /* 5 */
    {7, 4, 4, 7, 5, 5, 7}, /* 6 */
    {7, 1, 1, 2, 2, 2, 2}, /* 7 */
    {7, 5, 5, 7, 5, 5, 7}, /* 8 */
    {7, 5, 5, 7, 1, 1, 7}, /* 9 */
};
static const uint8_t FONT_N3_DASH[7] = {0, 0, 0, 7, 0, 0, 0};
/* Дата: 4×7, шире узких 3×7. Бит 0x08 — левый столбец. */
static const uint8_t FONT_N4[][7] = {
    {6, 9, 9, 9, 9, 9, 6},   /* 0 */
    {2, 6, 2, 2, 2, 2, 7},   /* 1 */
    {6, 9, 1, 2, 4, 8, 15},  /* 2 */
    {14, 1, 1, 6, 1, 1, 14}, /* 3 */
    {2, 6, 10, 15, 2, 2, 2}, /* 4 */
    {15, 8, 8, 14, 1, 1, 14},/* 5 */
    {6, 8, 8, 14, 9, 9, 6},  /* 6 */
    {15, 1, 2, 2, 4, 4, 4},  /* 7 */
    {6, 9, 9, 6, 9, 9, 6},   /* 8 */
    {6, 9, 9, 7, 1, 1, 6},   /* 9 */
};
static const uint8_t FONT_N4_DASH[7] = {0, 0, 0, 15, 0, 0, 0};
/* Климат на экране времени: 3×5, по высоте ниже цифр ЧЧ:ММ. */
static const uint8_t FONT_C5[][5] = {
    {7, 5, 5, 5, 7}, /* 0 */
    {2, 6, 2, 2, 7}, /* 1 */
    {7, 1, 7, 4, 7}, /* 2 */
    {7, 1, 7, 1, 7}, /* 3 */
    {5, 5, 7, 1, 1}, /* 4 */
    {7, 4, 7, 1, 7}, /* 5 */
    {7, 4, 7, 5, 7}, /* 6 */
    {7, 1, 2, 2, 2}, /* 7 */
    {7, 5, 7, 5, 7}, /* 8 */
    {7, 5, 7, 1, 7}, /* 9 */
};
static const uint8_t FONT_C5_DASH[5] = {0, 0, 7, 0, 0};

static void blit_n3(int16_t x0, const uint8_t *g)
{
    for (uint8_t y = 0; y < 7; y++) {
        uint8_t v = g[y];
        for (uint8_t c = 0; c < 3; c++) {
            int16_t x = (int16_t)(x0 + c);
            if (x >= 0 && x < COLS && (v & 0x04))
                fb[y][x] = 1;
            v <<= 1;
        }
    }
}

static void blit_n4(int16_t x0, const uint8_t *g)
{
    for (uint8_t y = 0; y < 7; y++) {
        uint8_t v = g[y];
        for (uint8_t c = 0; c < 4; c++) {
            int16_t x = (int16_t)(x0 + c);
            if (x >= 0 && x < COLS && (v & 0x08))
                fb[y][x] = 1;
            v <<= 1;
        }
    }
}

static void blit_c5(int16_t x0, const uint8_t *g)
{
    for (uint8_t y = 0; y < 5; y++) {
        uint8_t v = g[y];
        for (uint8_t c = 0; c < 3; c++) {
            int16_t x = (int16_t)(x0 + c);
            if (x >= 0 && x < COLS && (v & 0x04))
                fb[y + 2][x] = 1;
            v <<= 1;
        }
    }
}

static void draw_n3_num(int16_t x, int16_t val, uint8_t ok)
{
    if (!ok || val < 0 || val > 99) {
        blit_c5(x, FONT_C5_DASH);
        blit_c5((int16_t)(x + 4), FONT_C5_DASH);
        return;
    }
    blit_c5(x, FONT_C5[val / 10]);
    blit_c5((int16_t)(x + 4), FONT_C5[val % 10]);
}

/* Маленький нолик сверху сразу после числа температуры. */
static void blit_deg_small(int16_t x0)
{
    static const uint8_t g[3] = {2, 5, 2}; /* 010 / 101 / 010 */
    for (uint8_t y = 0; y < 3; y++) {
        uint8_t v = g[y];
        for (uint8_t c = 0; c < 3; c++) {
            int16_t x = (int16_t)(x0 + c);
            if (x >= 0 && x < COLS && (v & 0x04))
                fb[y + 1][x] = 1;
            v <<= 1;
        }
    }
}

static void draw_climate_combo(void)
{
    /* Время 0…26; температура 30, нолик 38, влажность у края 43…49. */
    draw_n3_num(30, dht_t, dht_ok);
    blit_deg_small(38);
    draw_n3_num(43, dht_h, dht_ok);
}

static uint8_t page_count(void)
{
    return (uint8_t)(show_txt + show_time + show_date + show_dht);
}

static uint8_t cal_present(void)
{
    return (uint8_t)(remind[0] != 0);
}

static uint8_t td_cycle(void)
{
    return (uint8_t)((show_time && show_date) || (show_dht && page_count() > 1));
}

/* ЧЧ:ММ: между цифрами 1 px, от мигающих точек по 2 px. Точки — одна колонка. */
static void draw_time_row(void)
{
    static const int16_t DIG_X[4] = {0, 6, 16, 22};
    for (uint8_t i = 0; i < 4; i++) {
        char c = show[i < 2 ? i : (uint8_t)(i + 1)];
        blit_glyph(DIG_X[i], glyph_ascii(c));
    }
    if (show[2] == ':') {
        fb[1][13] = 1;
        fb[5][13] = 1;
    }
}

static void draw_date_row(void);

static uint8_t ip_text_w(const char *s)
{
    uint8_t w = 0;
    uint8_t any = 0;
    for (; *s; s++) {
        if (any)
            w = (uint8_t)(w + 1);
        any = 1;
        w = (uint8_t)(w + ((*s == '.') ? 1 : 4));
    }
    return w;
}

static void draw_ip_row(void)
{
    uint8_t w = ip_text_w(show);
    int16_t x = (w < COLS) ? (int16_t)((COLS - w) / 2) : 0;
    for (const char *s = show; *s; s++) {
        if (*s == '.') {
            if (x >= 0 && x < COLS) {
                fb[5][x] = 1;
                fb[6][x] = 1;
            }
            x = (int16_t)(x + 2);
        } else if (*s >= '0' && *s <= '9') {
            blit_n4(x, FONT_N4[*s - '0']);
            x = (int16_t)(x + 5);
        }
    }
}

static void render_show(void)
{
    clear_fb();
    int16_t x;
    uint8_t scrolling = (uint8_t)(boot_scroll || remind_on || (td_cycle() && td_phase == 0 && show_txt && text_w > COLS) || (!td_cycle() && text_w > COLS));
    if (time_layout && !scrolling) {
        draw_time_row();
        if (climate_combo)
            draw_climate_combo();
        return;
    }
    if (date_layout && !scrolling) {
        draw_date_row();
        return;
    }
    if (ip_layout) {
        draw_ip_row();
        return;
    }
    if (!scrolling)
        x = 0;
    else
        x = (int16_t)COLS - (int16_t)scroll;
    const char *s = show;
    char prev = 0;
    uint8_t idx = 0;
    while (*s) {
        const uint8_t *g;
        uint8_t n = glyph_utf8(s, &g);
        char cur = (n == 1) ? s[0] : 0;
        if (celsius_after_digit(prev, cur))
            x = (int16_t)(x + TEMP_C_SHIFT);
        s += n;
        blit_glyph(x, g);
        x = (int16_t)(x + glyph_advance(idx));
        prev = cur;
        idx++;
        if (x >= COLS)
            break;
    }
    if (climate_combo && !scrolling)
        draw_climate_combo();
}

static void local_tm(struct tm *out)
{
    time_t now = time(nullptr) + (time_t)tz_min * 60;
    gmtime_r(&now, out);
}

static void append_show(const char *s)
{
    size_t n = strlen(show);
    if (n && n + 2 < sizeof(show)) {
        show[n++] = ' ';
        show[n++] = ' ';
        show[n] = 0;
    }
    strncat(show, s, sizeof(show) - strlen(show) - 1);
}

static void fill_time(char *part, size_t n)
{
    struct tm tmv;
    char sep = ':';
    if (time_ok) {
        local_tm(&tmv);
        if (tmv.tm_sec & 1)
            sep = ' ';
        snprintf(part, n, "%02d%c%02d", tmv.tm_hour, sep, tmv.tm_min);
    } else {
        strncpy(part, "--:--", n);
        part[n - 1] = 0;
    }
}

static void fill_temp(char *part, size_t n)
{
    if (dht_ok)
        snprintf(part, n, "%dC", (int)dht_t);
    else {
        strncpy(part, "--C", n);
        part[n - 1] = 0;
    }
}

static void fill_hum(char *part, size_t n)
{
    if (dht_ok)
        snprintf(part, n, "%d", (int)dht_h);
    else {
        strncpy(part, "--", n);
        part[n - 1] = 0;
    }
}

static void fill_date(char *part, size_t n)
{
    static const char *WD[7] = {"ВС", "ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ"};
    struct tm tmv;
    if (time_ok) {
        local_tm(&tmv);
        snprintf(part, n, "%s %02d.%02d.%02d", WD[tmv.tm_wday],
                 tmv.tm_mday, tmv.tm_mon + 1, (tmv.tm_year + 1900) % 100);
    } else {
        strncpy(part, "-- --.--.--", n);
        part[n - 1] = 0;
    }
}

/* Дата: крупные 2 буквы дня недели, затем цифры 4×7 ДД.ММ.ГГ. */
static void draw_date_row(void)
{
    static const char *WD[7] = {"ВС", "ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ"};
    const uint8_t *g;
    int16_t x = 2; /* блок 46 px: 11 + 2 + 33, по центру 50 */
    if (time_ok) {
        struct tm tmv;
        const char *wd;
        uint8_t i;
        int vals[3];
        local_tm(&tmv);
        wd = WD[tmv.tm_wday];
        glyph_utf8(wd, &g);
        blit_glyph(x, g);
        glyph_utf8(wd + 2, &g);
        blit_glyph((int16_t)(x + 6), g);
        vals[0] = tmv.tm_mday;
        vals[1] = tmv.tm_mon + 1;
        vals[2] = (tmv.tm_year + 1900) % 100;
        x = (int16_t)(x + 13);
        for (i = 0; i < 3; i++) {
            blit_n4(x, FONT_N4[vals[i] / 10]);
            blit_n4((int16_t)(x + 5), FONT_N4[vals[i] % 10]);
            x = (int16_t)(x + 10);
            if (i < 2) {
                fb[6][x] = 1;
                x = (int16_t)(x + 2);
            }
        }
    } else {
        blit_glyph(x, glyph_ascii('-'));
        blit_glyph((int16_t)(x + 6), glyph_ascii('-'));
        x = (int16_t)(x + 13);
        for (uint8_t i = 0; i < 3; i++) {
            blit_n4(x, FONT_N4_DASH);
            blit_n4((int16_t)(x + 5), FONT_N4_DASH);
            x = (int16_t)(x + 10);
            if (i < 2) {
                fb[6][x] = 1;
                x = (int16_t)(x + 2);
            }
        }
    }
}

static void fill_dht(char *part, size_t n)
{
    if (dht_ok)
        snprintf(part, n, "%dC %d", (int)dht_t, (int)dht_h);
    else {
        strncpy(part, "--C --", n);
        part[n - 1] = 0;
    }
}

static uint8_t phase_enabled(uint8_t p)
{
    if (p == 1 && show_time)
        return 1;
    if (p == 2 && show_date)
        return 1;
    if (p == 0 && show_txt)
        return 1;
    if (p == 3 && show_dht && !show_time)
        return 1;
    return 0;
}

static uint8_t first_enabled_phase(void)
{
    if (phase_enabled(1))
        return 1;
    if (phase_enabled(2))
        return 2;
    if (phase_enabled(0))
        return 0;
    return 3;
}

static uint8_t next_enabled_phase(uint8_t cur)
{
    static const uint8_t ORDER[4] = {1, 2, 0, 3};
    uint8_t i;
    uint8_t start = 0;
    for (i = 0; i < 4; i++) {
        if (ORDER[i] == cur)
            start = i;
    }
    for (i = 1; i <= 4; i++) {
        uint8_t p = ORDER[(uint8_t)((start + i) & 3)];
        if (phase_enabled(p))
            return p;
    }
    return first_enabled_phase();
}

static uint8_t clamp_u8(int v, uint8_t lo, uint8_t hi)
{
    if (v < (int)lo)
        return lo;
    if (v > (int)hi)
        return hi;
    return (uint8_t)v;
}

static uint32_t phase_hold_ms(uint8_t phase)
{
    if (phase == 1)
        return (uint32_t)hold_time_s * 1000UL;
    if (phase == 2)
        return (uint32_t)hold_date_s * 1000UL;
    if (phase == 3)
        return (uint32_t)hold_hum_s * 1000UL;
    return (uint32_t)hold_txt_s * 1000UL;
}

static void reset_td_cycle(void)
{
    td_phase = first_enabled_phase();
    td_passes = 0;
    td_phase_ms = millis();
    scroll = 0;
}

static uint8_t dht_fail_step;
static uint8_t dht_raw[5];

static int wait_dht_level(uint8_t level, uint16_t timeout_us)
{
    uint32_t t0 = micros();
    while ((uint8_t)digitalRead(PIN_DHT) != level) {
        if ((uint32_t)(micros() - t0) > timeout_us)
            return -1;
    }
    return (int)(micros() - t0);
}

static uint8_t dht_read_once(int16_t *t_out, int16_t *h_out)
{
    uint8_t data[5] = {0, 0, 0, 0, 0};
    dht_fail_step = 0;
    dht_raw[0] = dht_raw[1] = dht_raw[2] = dht_raw[3] = dht_raw[4] = 0;
    rows_off();
    pinMode(PIN_DHT, INPUT_PULLUP);
    delayMicroseconds(50);
    if (!digitalRead(PIN_DHT)) {
        dht_fail_step = 10; /* линия DATA уже в нуле: КЗ или перепутаны пины */
        return 0;
    }
    pinMode(PIN_DHT, OUTPUT);
    digitalWrite(PIN_DHT, LOW);
    delay(25);
    noInterrupts();
    pinMode(PIN_DHT, INPUT_PULLUP);
    delayMicroseconds(50);
    if (wait_dht_level(LOW, 1000) < 0) {
        interrupts();
        dht_fail_step = 1;
        return 0;
    }
    if (wait_dht_level(HIGH, 300) < 0) {
        interrupts();
        dht_fail_step = 2;
        return 0;
    }
    if (wait_dht_level(LOW, 300) < 0) {
        interrupts();
        dht_fail_step = 3;
        return 0;
    }
    for (uint8_t i = 0; i < 40; i++) {
        if (wait_dht_level(HIGH, 200) < 0) {
            interrupts();
            dht_fail_step = 4;
            return 0;
        }
        uint32_t t0 = micros();
        if (wait_dht_level(LOW, 250) < 0) {
            interrupts();
            dht_fail_step = 5;
            return 0;
        }
        if ((uint16_t)(micros() - t0) > 50)
            data[i >> 3] |= (uint8_t)(1 << (7 - (i & 7)));
    }
    interrupts();
    pinMode(PIN_DHT, INPUT_PULLUP);
    dht_raw[0] = data[0];
    dht_raw[1] = data[1];
    dht_raw[2] = data[2];
    dht_raw[3] = data[3];
    dht_raw[4] = data[4];
    uint8_t sum = (uint8_t)(data[0] + data[1] + data[2] + data[3]);
    if (sum != data[4]) {
        dht_fail_step = 6;
        return 0;
    }
    int16_t hum;
    int16_t tmp;
    /* DHT11 часто шлёт ненулевую десятую в байте 3. Это не DHT22. */
    if (data[0] <= 100 && data[2] <= 80 && !(data[2] & 0x80)) {
        hum = data[0];
        tmp = data[2];
    } else if (data[1] || data[3]) {
        hum = (int16_t)((((uint16_t)data[0] << 8) | data[1]) / 10);
        tmp = (int16_t)(((((uint16_t)(data[2] & 0x7F) << 8) | data[3]) / 10));
        if (data[2] & 0x80)
            tmp = (int16_t)-tmp;
    } else {
        hum = data[0];
        tmp = data[2];
    }
    if (hum > 100 || tmp > 80 || tmp < -20) {
        dht_fail_step = 7;
        return 0;
    }
    *h_out = hum;
    *t_out = tmp;
    return 1;
}

static uint8_t dht11_read(int16_t *t_out, int16_t *h_out)
{
    /* DHT11 нельзя опрашивать чаще ~1 с: повтор через 30 мс бесполезен. */
    return dht_read_once(t_out, h_out);
}

static void poll_dht(void)
{
    uint16_t gap = dht_ok ? 10000 : 2000;
    if (dht_last_ms && (millis() - dht_last_ms) < gap)
        return;
    dht_last_ms = millis();
    int16_t t, h;
    if (dht11_read(&t, &h)) {
        dht_t = t;
        dht_h = h;
        dht_ok = 1;
        Serial.print("DHT ");
        Serial.print(dht_t);
        Serial.print("C ");
        Serial.print(dht_h);
        Serial.println("%");
        if (!boot_ip_hold && !remind_on && show_dht && (!td_cycle() || td_phase == 1 || td_phase == 3))
            build_show();
    } else {
        dht_ok = 0;
        Serial.print("DHT нет ответа step=");
        Serial.print(dht_fail_step);
        Serial.print(" idle=");
        Serial.print(digitalRead(PIN_DHT));
        Serial.print(" raw=");
        Serial.print(dht_raw[0]);
        Serial.print(',');
        Serial.print(dht_raw[1]);
        Serial.print(',');
        Serial.print(dht_raw[2]);
        Serial.print(',');
        Serial.print(dht_raw[3]);
        Serial.print(',');
        Serial.println(dht_raw[4]);
    }
}

static void build_show(void)
{
    char part[24];
    show[0] = 0;
    show_pitch = 6;
    time_layout = 0;
    climate_combo = 0;
    date_layout = 0;
    ip_layout = 0;
    if (td_cycle()) {
        if (td_phase == 0) {
            if (cal_present())
                append_show(remind);
            else
                append_show(msg[0] ? msg : " ");
        } else if (td_phase == 1) {
            fill_time(part, sizeof(part));
            time_layout = 1;
            strncpy(show, part, sizeof(show) - 1);
            if (show_dht)
                climate_combo = 1;
        } else if (td_phase == 2) {
            fill_date(part, sizeof(part));
            date_layout = 1;
            strncpy(show, part, sizeof(show) - 1);
        } else {
            fill_hum(part, sizeof(part));
            append_show(part);
        }
    } else {
        if (show_txt)
            append_show(msg[0] ? msg : " ");
        if (show_time) {
            fill_time(part, sizeof(part));
            time_layout = 1;
            if (show_dht)
                climate_combo = 1;
            append_show(part);
        } else if (show_dht) {
            fill_dht(part, sizeof(part));
            append_show(part);
        }
        if (show_date) {
            fill_date(part, sizeof(part));
            if (!show_txt && !show_time && !show_dht)
                date_layout = 1;
            append_show(part);
        }
    }
    if (!show[0])
        strncpy(show, " ", sizeof(show) - 1);
    text_w = measure_text(show);
    if (text_w < 6)
        text_w = 6;
    if (text_w <= COLS)
        scroll = 0;
    render_show();
}

static void save_state(void)
{
    prefs.putString("txt", msg);
    prefs.putUShort("spd", scroll_ms);
    prefs.putUChar("txt_on", show_txt);
    prefs.putUChar("tm_on", show_time);
    prefs.putUChar("dt_on", show_date);
    prefs.putUChar("dht_on", show_dht);
    prefs.putShort("tz", tz_min);
    prefs.putUChar("bri", brightness);
    prefs.putUChar("h_txt", hold_txt_s);
    prefs.putUChar("h_tm", hold_time_s);
    prefs.putUChar("h_dt", hold_date_s);
    prefs.putUChar("h_hum", hold_hum_s);
}

static void apply_phone_time(time_t ts, int16_t tz)
{
    /* После NTP браузер время не трогает. В STA пояс всегда MSK. */
    if (ntp_synced)
        return;
    if (ts < 1700000000)
        return;
    struct timeval tv;
    tv.tv_sec = ts;
    tv.tv_usec = 0;
    settimeofday(&tv, nullptr);
    if (wifi_sta)
        tz_min = 180;
    else if (tz >= -720 && tz <= 840)
        tz_min = tz;
    time_ok = 1;
    last_sec = -1;
    save_state();
    build_show();
    Serial.print("TIME ok tz=");
    Serial.println(tz_min);
}

static void apply_msg(const char *s)
{
    strncpy(msg, s, sizeof(msg) - 1);
    msg[sizeof(msg) - 1] = 0;
    if (!msg[0])
        strncpy(msg, " ", sizeof(msg) - 1);
    scroll = 0;
    save_state();
    build_show();
    Serial.print("TXT ");
    Serial.println(msg);
}

static String html_escape(const char *s)
{
    String o;
    o.reserve(strlen(s) + 8);
    for (; *s; s++) {
        if (*s == '&')
            o += "&amp;";
        else if (*s == '<')
            o += "&lt;";
        else if (*s == '>')
            o += "&gt;";
        else if (*s == '"')
            o += "&quot;";
        else
            o += *s;
    }
    return o;
}

static void handle_sync(void)
{
    if (http.hasArg("ts")) {
        time_t ts = (time_t)http.arg("ts").toInt();
        int16_t tz = http.hasArg("tz") ? (int16_t)http.arg("tz").toInt() : tz_min;
        apply_phone_time(ts, tz);
    }
    http.send(200, "text/plain", time_ok ? "OK" : "NO");
}

static void handle_root(void)
{
    String page;
    page.reserve(4600);
    page += F("<!DOCTYPE html><html lang=ru><head><meta charset=utf-8>"
              "<meta name=viewport content='width=device-width,initial-scale=1'>"
              "<title>Бегущая строка</title><style>"
              "body{font-family:sans-serif;margin:16px;background:#111;color:#eee}"
              "textarea,input[type=range],button{width:100%;font-size:18px;margin:8px 0;box-sizing:border-box}"
              "textarea{height:110px}button{padding:12px;background:#c00;color:#fff;border:0}"
              "label{display:block;margin-top:12px}"
              "label.chk{display:flex;align-items:center;gap:10px;margin-top:10px}"
              "input[type=checkbox]{width:22px;height:22px}</style></head><body>"
              "<h2>CAR 3-750S</h2><form method=POST action=/set id=f>"
              "<label class=chk><input type=checkbox name=ct value=1");
    if (show_txt)
        page += F(" checked");
    page += F(">Текст</label><textarea name=t maxlength=160>");
    page += html_escape(msg);
    page += F("</textarea>"
              "<label class=chk><input type=checkbox name=tm value=1");
    if (show_time)
        page += F(" checked");
    page += F(">Время</label>"
              "<label class=chk><input type=checkbox name=dt value=1");
    if (show_date)
        page += F(" checked");
    page += F(">Дата</label>"
              "<label class=chk><input type=checkbox name=dh value=1");
    if (show_dht)
        page += F(" checked");
    page += F(">Климат DHT11</label>"
              "<p id=dht style='opacity:.8'>");
    if (dht_ok) {
        page += F("Сейчас: ");
        page += String(dht_t);
        page += F(" C, ");
        page += String(dht_h);
        page += F(" %");
    } else {
        page += F("DHT11: нет данных, шаг ");
        page += String(dht_fail_step);
        page += F(", линия ");
        page += digitalRead(PIN_DHT) ? F("1") : F("0");
    }
    page += F("</p><p id=devclk style='opacity:.8'>Часы табло: ");
    if (time_ok) {
        struct tm tmv;
        char clk[24];
        local_tm(&tmv);
        snprintf(clk, sizeof(clk), "%02d:%02d:%02d  %02d.%02d.%02d",
                 tmv.tm_hour, tmv.tm_min, tmv.tm_sec,
                 tmv.tm_mday, tmv.tm_mon + 1, (tmv.tm_year + 1900) % 100);
        page += clk;
        page += ntp_synced ? F(" NTP") : F(" тел.");
    } else {
        page += F("нет");
    }
    page += F("</p>"
              "<p id=clk style='opacity:.8'>Часы телефона: —</p>"
              "<input type=hidden name=ts id=ts>"
              "<input type=hidden name=tz id=tz>"
              "<label>Пауза шага, мс (меньше = быстрее)</label>"
              "<input type=range name=s min=30 max=250 value=");
    page += String(scroll_ms);
    page += F(" oninput='v.textContent=this.value'><div id=v>");
    page += String(scroll_ms);
    page += F("</div><label>Яркость 1…10</label>"
              "<input type=range name=b min=1 max=10 value=");
    page += String(brightness);
    page += F(" oninput='bv.textContent=this.value'><div id=bv>");
    page += String(brightness);
    page += F("</div><label>Текст, с</label>"
              "<input type=range name=ht min=1 max=30 value=");
    page += String(hold_txt_s);
    page += F(" oninput='htv.textContent=this.value'><div id=htv>");
    page += String(hold_txt_s);
    page += F("</div><label>Время, с</label>"
              "<input type=range name=hm min=1 max=60 value=");
    page += String(hold_time_s);
    page += F(" oninput='hmv.textContent=this.value'><div id=hmv>");
    page += String(hold_time_s);
    page += F("</div><label>Дата, с</label>"
              "<input type=range name=hd min=1 max=30 value=");
    page += String(hold_date_s);
    page += F(" oninput='hdv.textContent=this.value'><div id=hdv>");
    page += String(hold_date_s);
    page += F("</div><label>Влажность, с</label>"
              "<input type=range name=hh min=1 max=30 value=");
    page += String(hold_hum_s);
    page += F(" oninput='hhv.textContent=this.value'><div id=hhv>");
    page += String(hold_hum_s);
    page += F("</div><button type=submit>Показать</button></form>"
              "<p>Веб: http://");
    page += ip_txt;
    page += F("</p>"
              "<script>"
              "function nowPair(){var d=new Date();"
              "return {ts:Math.floor(d.getTime()/1000),tz:-d.getTimezoneOffset(),"
              "txt:d.toLocaleString()};}"
              "function fill(){var p=nowPair();"
              "document.getElementById('ts').value=p.ts;"
              "document.getElementById('tz').value=p.tz;"
              "document.getElementById('clk').textContent='Часы телефона: '+p.txt;}"
              "function sync(){fill();var p=nowPair();"
              "fetch('/sync?ts='+p.ts+'&tz='+p.tz).catch(function(){});}"
              "fill();sync();setInterval(sync,15000);"
              "document.getElementById('f').addEventListener('submit',fill);"
              "</script></body></html>");
    http.send(200, "text/html; charset=utf-8", page);
}

static void handle_set(void)
{
    show_txt = http.hasArg("ct") ? 1 : 0;
    show_time = http.hasArg("tm") ? 1 : 0;
    show_date = http.hasArg("dt") ? 1 : 0;
    show_dht = http.hasArg("dh") ? 1 : 0;
    if (!show_txt && !show_time && !show_date && !show_dht)
        show_txt = 1;
    if (http.hasArg("t")) {
        strncpy(msg, http.arg("t").c_str(), sizeof(msg) - 1);
        msg[sizeof(msg) - 1] = 0;
        if (!msg[0])
            strncpy(msg, " ", sizeof(msg) - 1);
    }
    if (http.hasArg("s")) {
        int v = http.arg("s").toInt();
        if (v < 30)
            v = 30;
        if (v > 250)
            v = 250;
        scroll_ms = (uint16_t)v;
    }
    if (http.hasArg("b"))
        apply_brightness((uint8_t)http.arg("b").toInt());
    if (http.hasArg("ht"))
        hold_txt_s = clamp_u8(http.arg("ht").toInt(), 1, 30);
    if (http.hasArg("hm"))
        hold_time_s = clamp_u8(http.arg("hm").toInt(), 1, 60);
    if (http.hasArg("hd"))
        hold_date_s = clamp_u8(http.arg("hd").toInt(), 1, 30);
    if (http.hasArg("hh"))
        hold_hum_s = clamp_u8(http.arg("hh").toInt(), 1, 30);
    if (http.hasArg("ts")) {
        time_t ts = (time_t)http.arg("ts").toInt();
        int16_t tz = http.hasArg("tz") ? (int16_t)http.arg("tz").toInt() : tz_min;
        apply_phone_time(ts, tz);
    }
    scroll = 0;
    reset_td_cycle();
    save_state();
    build_show();
    Serial.print("SHOW t=");
    Serial.print(show_txt);
    Serial.print(" tm=");
    Serial.print(show_time);
    Serial.print(" dt=");
    Serial.print(show_date);
    Serial.print(" dht=");
    Serial.print(show_dht);
    Serial.print(" bri=");
    Serial.println(brightness);
    http.sendHeader("Location", "/");
    http.send(303, "text/plain", "OK");
}

static void ip_to_txt(IPAddress ip)
{
    snprintf(ip_txt, sizeof(ip_txt), "%u.%u.%u.%u", ip[0], ip[1], ip[2], ip[3]);
}

static int8_t wifi_rssi_of(const char *ssid, int n)
{
    int8_t best = -127;
    for (int i = 0; i < n; i++) {
        if (WiFi.SSID(i) == ssid) {
            int8_t r = (int8_t)WiFi.RSSI(i);
            if (r > best)
                best = r;
        }
    }
    return best;
}

static uint8_t wifi_try(const char *ssid)
{
    Serial.print("STA ");
    Serial.println(ssid);
    WiFi.disconnect(false, false);
    panel_pump(80);
    WiFi.mode(WIFI_STA);
    panel_status(ssid);
    WiFi.begin(ssid, STA_PASS);
    uint32_t t0 = millis();
    while (WiFi.status() != WL_CONNECTED && (millis() - t0) < 12000)
        panel_pump(40);
    if (WiFi.status() == WL_CONNECTED) {
        Serial.print("STA rssi ");
        Serial.println(WiFi.RSSI());
        return 1;
    }
    Serial.print("STA fail ");
    Serial.println(ssid);
    WiFi.disconnect(false, false);
    return 0;
}

static void ntp_start(void)
{
    /* Шлюз AiNET на NTP не отвечает; NIST с этой сети тоже молчит. */
    configTime(0, 0, "pool.ntp.org", "ru.pool.ntp.org", "europe.pool.ntp.org");
    ntp_last_ms = millis();
}

static void ntp_poll(void)
{
    if (!wifi_sta)
        return;
    time_t now = time(nullptr);
    if (now > 1700000000) {
        if (!ntp_synced) {
            ntp_synced = 1;
            time_ok = 1;
            tz_min = 180;
            last_sec = -1;
            prefs.putShort("tz", tz_min);
            struct tm tmv;
            local_tm(&tmv);
            Serial.print("NTP ok ");
            Serial.print(tmv.tm_hour);
            Serial.print(':');
            if (tmv.tm_min < 10)
                Serial.print('0');
            Serial.print(tmv.tm_min);
            Serial.print(" tz=");
            Serial.println(tz_min);
            if (!boot_scroll && !boot_ip_hold && !remind_on)
                build_show();
        }
        return;
    }
    if (millis() - ntp_last_ms > 15000) {
        ntp_start();
    }
}

static void remind_begin(void)
{
    strncpy(show, remind, sizeof(show) - 1);
    show[sizeof(show) - 1] = 0;
    if (!show[0])
        strncpy(show, " ", sizeof(show) - 1);
    time_layout = 0;
    climate_combo = 0;
    date_layout = 0;
    ip_layout = 0;
    show_pitch = 6;
    text_w = measure_text(show);
    scroll = 0;
    remind_on = 1;
    remind_passes = 0;
    remind_pending = 0;
    last_scroll_ms = millis();
    render_show();
    Serial.print("REMIND ");
    Serial.println(show);
}

static void handle_remind(void)
{
    String t = http.hasArg("t") ? http.arg("t") : "";
    t.trim();
    if (!t.length()) {
        http.send(400, "text/plain; charset=utf-8", "нет текста");
        return;
    }
    strncpy(remind, t.c_str(), sizeof(remind) - 1);
    remind[sizeof(remind) - 1] = 0;
    prefs.putString("cal", remind);
    remind_pending = 0;
    Serial.print("CAL ");
    Serial.println(remind);
    http.send(200, "text/plain; charset=utf-8", "OK");
}

static void handle_clock(void)
{
    char buf[64];
    if (!time_ok) {
        http.send(200, "text/plain; charset=utf-8", "нет");
        return;
    }
    struct tm tmv;
    local_tm(&tmv);
    snprintf(buf, sizeof(buf), "%02d:%02d:%02d %02d.%02d.%02d tz=%d ntp=%d",
             tmv.tm_hour, tmv.tm_min, tmv.tm_sec,
             tmv.tm_mday, tmv.tm_mon + 1, (tmv.tm_year + 1900) % 100,
             (int)tz_min, (int)ntp_synced);
    http.send(200, "text/plain; charset=utf-8", buf);
}

static void boot_ip_start(void)
{
    strncpy(show, ip_txt, sizeof(show) - 1);
    show[sizeof(show) - 1] = 0;
    time_layout = 0;
    climate_combo = 0;
    date_layout = 0;
    ip_layout = 1;
    show_pitch = 6;
    text_w = ip_text_w(show);
    scroll = 0;
    boot_scroll = 0;
    boot_ip_hold = 1;
    boot_passes = 0;
    last_scroll_ms = millis();
    boot_ip_ms = millis();
    render_show();
    Serial.print("IP SHOW ");
    Serial.println(show);
}

static void wifi_start(void)
{
    wifi_sta = 0;
    WiFi.persistent(false);
    WiFi.mode(WIFI_STA);
    WiFi.setSleep(false);
    WiFi.disconnect(true, false);
    panel_status("WIFI");
    panel_pump(50);
    WiFi.scanNetworks(true, false);
    int nscan = WIFI_SCAN_RUNNING;
    uint32_t scan_t0 = millis();
    while ((nscan = WiFi.scanComplete()) == WIFI_SCAN_RUNNING && (millis() - scan_t0) < 8000)
        scan_once();
    int8_t r1 = -127;
    int8_t r2 = -127;
    if (nscan > 0) {
        r1 = wifi_rssi_of(STA_SSID1, nscan);
        r2 = wifi_rssi_of(STA_SSID2, nscan);
    }
    Serial.print("SCAN ");
    Serial.print(STA_SSID1);
    Serial.print("=");
    Serial.print(r1);
    Serial.print(" ");
    Serial.print(STA_SSID2);
    Serial.print("=");
    Serial.println(r2);
    WiFi.scanDelete();
    const char *first = STA_SSID1;
    const char *second = STA_SSID2;
    if (r2 > r1) {
        first = STA_SSID2;
        second = STA_SSID1;
    }
    uint8_t linked = 0;
    if (r1 > -127 || r2 > -127)
        linked = wifi_try(first) || wifi_try(second);
    else
        linked = wifi_try(STA_SSID2) || wifi_try(STA_SSID1);
    if (!linked) {
        WiFi.mode(WIFI_AP);
        WiFi.softAP(AP_SSID, AP_PASS);
        ip_to_txt(WiFi.softAPIP());
        Serial.print("AP ");
        Serial.print(AP_SSID);
        Serial.print("  IP ");
        Serial.println(ip_txt);
    } else {
        wifi_sta = 1;
        ntp_synced = 0;
        tz_min = 180;
        ip_to_txt(WiFi.localIP());
        Serial.print("STA ok ");
        Serial.print(WiFi.SSID());
        Serial.print("  IP ");
        Serial.println(ip_txt);
        ntp_start();
    }
    http.on("/", HTTP_GET, handle_root);
    http.on("/set", HTTP_POST, handle_set);
    http.on("/sync", HTTP_GET, handle_sync);
    http.on("/clock", HTTP_GET, handle_clock);
    http.on("/remind", HTTP_GET, handle_remind);
    http.on("/remind", HTTP_POST, handle_remind);
    http.begin();
}

static void poll_serial(void)
{
    static char line[161];
    static uint8_t n;
    while (Serial.available()) {
        char c = (char)Serial.read();
        if (c == '\r')
            continue;
        if (c == '\n') {
            line[n] = 0;
            if (n)
                apply_msg(line);
            n = 0;
            continue;
        }
        if ((c == 'z' || c == 'Z') && n == 0) {
            force_blank ^= 1;
            Serial.print("BLANK ");
            Serial.println(force_blank);
            continue;
        }
        if (c == '+' && n == 0) {
            if (scroll_ms > 30)
                scroll_ms = (uint16_t)(scroll_ms - 10);
            save_state();
            Serial.print("SPD ");
            Serial.println(scroll_ms);
            continue;
        }
        if (c == '-' && n == 0) {
            if (scroll_ms < 250)
                scroll_ms = (uint16_t)(scroll_ms + 10);
            save_state();
            Serial.print("SPD ");
            Serial.println(scroll_ms);
            continue;
        }
        if (n < sizeof(line) - 1)
            line[n++] = c;
    }
}

void setup(void)
{
    Serial.begin(115200);
    pinMode(PIN_DATA, OUTPUT);
    pinMode(PIN_CLK, OUTPUT);
    pinMode(PIN_LAT, OUTPUT);
    pinMode(PIN_DHT, INPUT_PULLUP);
    for (uint8_t r = 0; r < ROWS; r++) {
        pinMode(PIN_ROW[r], OUTPUT);
        digitalWrite(PIN_ROW[r], HIGH);
    }
    rows_off();
    prefs.begin("marquee", false);
    {
        String saved = prefs.getString("txt", msg);
        uint16_t spd = prefs.getUShort("spd", scroll_ms);
        if (spd >= 30 && spd <= 250)
            scroll_ms = spd;
        show_txt = prefs.getUChar("txt_on", 1);
        show_time = prefs.getUChar("tm_on", 0);
        show_date = prefs.getUChar("dt_on", 0);
        show_dht = prefs.getUChar("dht_on", 1);
        tz_min = prefs.getShort("tz", 180);
        if (tz_min < -720 || tz_min > 840)
            tz_min = 180;
        apply_brightness(prefs.getUChar("bri", 8));
        hold_txt_s = clamp_u8(prefs.getUChar("h_txt", 5), 1, 30);
        hold_time_s = clamp_u8(prefs.getUChar("h_tm", 20), 1, 60);
        hold_date_s = clamp_u8(prefs.getUChar("h_dt", 4), 1, 30);
        {
            String cal = prefs.getString("cal", "");
            strncpy(remind, cal.c_str(), sizeof(remind) - 1);
            remind[sizeof(remind) - 1] = 0;
        }
        hold_hum_s = clamp_u8(prefs.getUChar("h_hum", 3), 1, 30);
        if (!show_txt && !show_time && !show_date && !show_dht)
            show_txt = 1;
        strncpy(msg, saved.c_str(), sizeof(msg) - 1);
        msg[sizeof(msg) - 1] = 0;
        if (!msg[0])
            strncpy(msg, " ", sizeof(msg) - 1);
        reset_td_cycle();
        build_show();
    }
    panel_pump(2000);
    poll_dht();
    wifi_start();
    panel_blank();
    blank_until_ms = millis() + 800;
    boot_ip_start();
    Serial.println("MARQUEE V1.32  CAR 3-750S / ESP32-C3");
    Serial.print("WEB http://");
    Serial.println(ip_txt);
    Serial.println("Serial: строка + Enter; + быстрее; - медленнее; Z гашение");
}

void loop(void)
{
    http.handleClient();
    poll_serial();
    poll_dht();
    ntp_poll();
    if (wifi_sta && WiFi.status() != WL_CONNECTED) {
        wifi_sta = 0;
        wifi_start();
        boot_ip_start();
    }
    if (force_blank || (int32_t)(millis() - blank_until_ms) < 0) {
        panel_blank();
        return;
    }
    if (boot_ip_hold) {
        uint8_t waited = (uint8_t)((millis() - boot_ip_ms) >= 10000);
        uint8_t ntp_ok = (uint8_t)(!wifi_sta || ntp_synced || (millis() - boot_ip_ms) >= 20000);
        if (waited && ntp_ok) {
            boot_ip_hold = 0;
            ip_layout = 0;
            reset_td_cycle();
            build_show();
        }
        scan_once();
        return;
    }
    if (remind_on) {
        if (millis() - last_scroll_ms >= scroll_ms) {
            last_scroll_ms = millis();
            scroll++;
            if (scroll > (uint16_t)(text_w + COLS)) {
                remind_passes++;
                scroll = 0;
                if (remind_passes >= 2) {
                    remind_on = 0;
                    reset_td_cycle();
                    build_show();
                } else {
                    render_show();
                }
            } else {
                render_show();
            }
        }
        scan_once();
        return;
    }
    if (boot_scroll) {
        if (millis() - last_scroll_ms >= scroll_ms) {
            last_scroll_ms = millis();
            scroll++;
            if (scroll > (uint16_t)(text_w + COLS)) {
                boot_passes++;
                scroll = 0;
                if (boot_passes >= 2) {
                    boot_scroll = 0;
                    reset_td_cycle();
                    build_show();
                } else {
                    render_show();
                }
            } else {
                render_show();
            }
        }
        scan_once();
        return;
    }
    if (show_time || show_date) {
        if (time_ok) {
            struct tm tmv;
            local_tm(&tmv);
            if (tmv.tm_sec != last_sec) {
                last_sec = tmv.tm_sec;
                build_show();
            }
        }
    }
    if (td_cycle()) {
        if (td_phase == 0) {
            if (text_w > COLS && millis() - last_scroll_ms >= scroll_ms) {
                last_scroll_ms = millis();
                scroll++;
                if (scroll > (uint16_t)(text_w + COLS)) {
                    td_phase = next_enabled_phase(0);
                    td_phase_ms = millis();
                    scroll = 0;
                    build_show();
                } else {
                    render_show();
                }
            } else if (text_w <= COLS && millis() - td_phase_ms >= phase_hold_ms(0)) {
                td_phase = next_enabled_phase(0);
                td_phase_ms = millis();
                build_show();
            }
        } else if (millis() - td_phase_ms >= phase_hold_ms(td_phase)) {
            if (td_phase == 2 && cal_present()) {
                date_shows++;
                Serial.print("DATE ");
                Serial.println(date_shows);
                if ((date_shows & 1) == 0) {
                    remind_begin();
                    scan_once();
                    return;
                }
            }
            uint8_t nxt = next_enabled_phase(td_phase);
            if (nxt == first_enabled_phase())
                reset_td_cycle();
            else {
                td_phase = nxt;
                td_phase_ms = millis();
            }
            build_show();
        }
    } else if (text_w > COLS && millis() - last_scroll_ms >= scroll_ms) {
        last_scroll_ms = millis();
        scroll++;
        if (scroll > (uint16_t)(text_w + COLS))
            scroll = 0;
        render_show();
    }
    scan_once();
}

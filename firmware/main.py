# RP2040 PCB business card  LED program (MicroPython)
# つなぐとLEDが流れる。USERボタンを押すたびに光り方が変わる。
# 流れる → 明滅 → きらきら → 全部点灯 → 消灯 → 流れるに戻る

from machine import Pin, PWM
import math
import random
import time

# ---- ここを変えて遊べる ----
BRIGHTNESS = 0.6    # 明るさ 0.0 - 1.0
CHASE_MS = 900      # 光が1周する時間（ミリ秒）
BREATHE_MS = 2800   # 明滅1回の時間（ミリ秒）

# 時計回り: 左上 D1, 右上 D2, 右下 D4, 左下 D3
LED_PINS = (18, 19, 21, 20)
BUTTON_PIN = 22
DEBOUNCE_MS = 30    # ボタンの細かい揺れを無視する時間

leds = [PWM(Pin(n)) for n in LED_PINS]
for led in leds:
    led.freq(1000)
    led.duty_u16(0)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)   # 押すと 0

sparkle_level = [0.0] * 4


def chase(t):
    """光が時計回りに流れ、後ろに尾を引く"""
    head = (t % CHASE_MS) / CHASE_MS * 4
    return [max(0.0, 1 - ((head - i) % 4) / 2.5) for i in range(4)]


def breathe(t):
    """全部がゆっくり明るく、暗くなる"""
    v = (1 - math.cos(2 * math.pi * (t % BREATHE_MS) / BREATHE_MS)) / 2
    return [v] * 4


def sparkle(t):
    """ランダムに光って、すっと消える"""
    for i in range(4):
        sparkle_level[i] *= 0.93
    if random.random() < 0.08:
        sparkle_level[random.randrange(4)] = 1.0
    return sparkle_level


def all_on(t):
    return [1.0] * 4


def all_off(t):
    return [0.0] * 4


MODES = (chase, breathe, sparkle, all_on, all_off)


def show(levels):
    for led, v in zip(leds, levels):
        # 2乗すると、目には明るさの変化がなめらかに見える
        led.duty_u16(int(65535 * BRIGHTNESS * v * v))


def main():
    mode = 0
    start = time.ticks_ms()
    stable = last = button.value()
    changed = start
    try:
        while True:
            now = time.ticks_ms()

            # ボタン: 状態が DEBOUNCE_MS 続いたら本物とみなす
            raw = button.value()
            if raw != last:
                last = raw
                changed = now
            elif raw != stable and time.ticks_diff(now, changed) >= DEBOUNCE_MS:
                stable = raw
                if stable == 0:
                    mode = (mode + 1) % len(MODES)
                    start = now

            show(MODES[mode](time.ticks_diff(now, start)))
            time.sleep_ms(10)
    finally:
        for led in leds:    # 途中で止めたらLEDを消す
            led.duty_u16(0)


main()

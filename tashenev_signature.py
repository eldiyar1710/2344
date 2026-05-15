import time
import sys
from unitree_sdk2py.core.channel import ChannelFactoryInitialize
from unitree_sdk2py.g1.loco.g1_loco_client import LocoClient
from unitree_sdk2py.g1.audio.g1_audio_client import AudioClient

def main():
    # Список возможных интерфейсов для Mac
    interfaces = ["en0", "en1", "en2", "en3", "en6"]
    
    if len(sys.argv) >= 2:
        interfaces = [sys.argv[1]]
    
    success = False
    for interface in interfaces:
        try:
            print(f"🔄 Пробуем подключиться через интерфейс: {interface}...")
            ChannelFactoryInitialize(0, interface)
            success = True
            break
        except Exception:
            print(f"❌ Интерфейс {interface} недоступен.")
            continue
    
    if not success:
        print("🛑 Ошибка: Не удалось инициализировать ни один сетевой интерфейс.")
        print("Убедитесь, что робот подключен кабелем или по Wi-Fi.")
        return
    
    # Инициализация клиентов управления движением и аудио/LED
    sport = LocoClient()
    sport.SetTimeout(10.0)
    sport.Init()
    
    audio = AudioClient()
    audio.SetTimeout(10.0)
    audio.Init()

    print("🚀 Запускаем фирменный манёвр Tashenev University...")

    # 1. Настройка громкости и цвета LED (Синий + Желтый - цвета университета)
    audio.SetVolume(90)
    audio.LedControl(0, 0, 255) # Синий
    
    # 2. Встать и поприветствовать голосом
    print("🤖 Встаем...")
    sport.Squat2StandUp()
    time.sleep(1)
    audio.TtsMaker("Сәлеметсіз бе! Добро пожаловать в Tashenev University!", 0)
    time.sleep(3)

    # 3. Поклон
    print("🙇 Поклон...")
    audio.LedControl(255, 255, 0) # Желтый
    # В LocoClient нет прямого Euler, используем маневры или Move
    sport.HighStand() # Вытянуться
    time.sleep(1)
    sport.LowStand()  # Присесть (имитация поклона)
    time.sleep(1)
    sport.HighStand()
    time.sleep(1)

    # 4. Взмах рукой (Приветствие)
    print("👋 Приветствие рукой...")
    audio.LedControl(0, 0, 255) # Синий
    sport.WaveHand()
    time.sleep(4)

    # 5. Рукопожатие
    print("🤝 Рукопожатие...")
    audio.TtsMaker("Меня зовут Аман, я ваш гид по университету.", 0)
    sport.ShakeHand()
    time.sleep(3)

    # 6. Финальный танец (поворот)
    print("💃 Фирменный поворот...")
    audio.LedControl(255, 255, 0) # Желтый
    sport.Move(0.0, 0.0, 0.8)   # Поворот влево
    time.sleep(2)
    sport.Move(0, 0, 0)         # Остановка
    
    # 7. Завершение
    audio.LedControl(0, 255, 0) # Зеленый - готовность
    audio.TtsMaker("Чем я могу вам помочь?", 0)
    print("✨ Манёвр завершён! Робот готов представлять университет.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 Остановлено пользователем")

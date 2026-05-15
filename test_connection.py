import os
import sys
import time

# Настройка окружения
robot_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, robot_dir)
sys.path.insert(0, os.path.join(robot_dir, "unitree_sdk2_python"))
os.environ["CYCLONEDDS_HOME"] = os.path.join(robot_dir, "cyclonedds/install")

print("=" * 60)
print("Тест подключения к роботу Unitree G1")
print("=" * 60)
print(f"PYTHONPATH: {sys.path[:3]}")
print(f"CYCLONEDDS_HOME: {os.environ.get('CYCLONEDDS_HOME')}")
print()

from unitree_sdk2py.core.channel import ChannelFactoryInitialize
from unitree_sdk2py.g1.loco.g1_loco_client import LocoClient
from unitree_sdk2py.g1.audio.g1_audio_client import AudioClient

# Список интерфейсов для проверки
interfaces = ["en0", "en1", "en2", "en3", "en6"]
if len(sys.argv) >= 2:
    interfaces = [sys.argv[1]]

success = False
sport_client = None
audio_client = None

for interface in interfaces:
    try:
        print(f"🔄 Пробуем интерфейс: {interface}")
        ChannelFactoryInitialize(0, interface)
        print(f"✅ Интерфейс {interface} инициализирован")
        
        # Попробуем инициализировать клиенты
        print("🔄 Инициализация LocoClient...")
        sport_client = LocoClient()
        sport_client.SetTimeout(5.0)
        sport_client.Init()
        print("✅ LocoClient готов")
        
        print("🔄 Инициализация AudioClient...")
        audio_client = AudioClient()
        audio_client.SetTimeout(5.0)
        audio_client.Init()
        print("✅ AudioClient готов")
        
        success = True
        break
        
    except Exception as e:
        print(f"❌ Ошибка с интерфейсом {interface}: {type(e).__name__}: {e}")
        continue

if not success:
    print("\n❌ Не удалось подключиться ни к одному интерфейсу!")
    print("Проверьте подключение робота по USB или Wi-Fi")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ Подключение успешно!")
print("=" * 60)
print("\nТеперь вы можете:")
print("1. Запустить фирменный манёвр: python3 tashenev_signature.py")
print("2. Запустить AI-мозг: python3 ai_brain.py <interface>")
print()

# Простой тест - попробуем только включить LED
try:
    print("🔄 Тест LED (зеленый)...")
    audio_client.LedControl(0, 255, 0)
    print("✅ LED должен быть зеленым")
    time.sleep(2)
    
    print("🔄 Тест LED (желтый)...")
    audio_client.LedControl(255, 255, 0)
    print("✅ LED должен быть желтым")
    time.sleep(2)
    
    print("🔄 Тест LED (синий)...")
    audio_client.LedControl(0, 0, 255)
    print("✅ LED должен быть синим")
    time.sleep(2)
    
    print("✅ Тест LED завершен")
    
except Exception as e:
    print(f"⚠️ Тест LED не удался (возможно, робот еще не готов): {e}")

print("\n✨ Тест подключения завершен!")

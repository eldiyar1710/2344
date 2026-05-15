import os
import sys
import time
import speech_recognition as sr
from openai import OpenAI
from unitree_sdk2py.core.channel import ChannelFactoryInitialize
from unitree_sdk2py.g1.audio.g1_audio_client import AudioClient
from unitree_sdk2py.g1.loco.g1_loco_client import LocoClient

# ================== НАСТРОЙКИ ==================
# Вставь сюда свой API ключ Grok (xAI) или OpenAI
# Если ключа пока нет, скрипт будет работать в режиме "заглушки"
GROK_API_KEY = "YOUR_GROK_API_KEY" 
BASE_URL = "https://api.x.ai/v1" # Для Grok

# Путь к базе знаний университета
KB_PATH = "university_kb.md"

class AmanBrain:
    def __init__(self, interface):
        # Инициализация робота
        ChannelFactoryInitialize(0, interface)
        self.audio = AudioClient()
        self.audio.Init()
        self.sport = LocoClient()
        self.sport.Init()
        
        # Инициализация AI
        self.client = OpenAI(api_key=GROK_API_KEY, base_url=BASE_URL) if GROK_API_KEY != "YOUR_GROK_API_KEY" else None
        self.recognizer = sr.Recognizer()
        
        # Загрузка знаний
        with open(KB_PATH, "r", encoding="utf-8") as f:
            self.knowledge_base = f.read()

    def get_ai_response(self, question):
        if not self.client:
            return "Извините, мой модуль искусственного интеллекта еще не настроен. Но я знаю, что вы в Tashenev University!"

        system_prompt = f"""
        Ты - Аман, официальный AI-представитель Tashenev University в Шымкенте. 
        Твоя задача - помогать абитуриентам и гостям. 
        Говори дружелюбно, профессионально и гордо.
        Используй эту базу знаний для ответов:
        {self.knowledge_base}
        
        Отвечай кратко (2-3 предложения), чтобы робот не говорил слишком долго. 
        Если тебя спрашивают на казахском - отвечай на казахском. Если на русском - на русском.
        """
        
        try:
            completion = self.client.chat.completions.create(
                model="grok-beta", # Или "gpt-4o" если используешь OpenAI
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": question}
                ]
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"Произошла ошибка при обращении к моему мозгу: {str(e)}"

    def listen(self):
        with sr.Microphone() as source:
            print("👂 Слушаю вас...")
            self.audio.LedControl(0, 255, 0) # Зеленый - слушаю
            audio_data = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            try:
                text = self.recognizer.recognize_google(audio_data, language="ru-RU")
                print(f"🗨️ Вы сказали: {text}")
                return text
            except:
                return None

    def speak_and_act(self, text):
        print(f"🤖 Аман: {text}")
        self.audio.LedControl(0, 0, 255) # Синий - говорю
        
        # Случайное движение во время речи для "живости"
        self.sport.WaveHand() 
        
        # Озвучка через робота
        self.audio.TtsMaker(text, 0)
        
        # Ждем завершения речи (примерно 150 слов в минуту)
        wait_time = len(text.split()) * 0.6 + 2
        time.sleep(wait_time)
        self.audio.LedControl(255, 255, 0) # Желтый - режим ожидания

    def run(self):
        self.speak_and_act("Сәлеметсіз бе! Я Аман, представитель Tashenev University. Я готов ответить на ваши вопросы.")
        
        while True:
            question = self.listen()
            if question:
                response = self.get_ai_response(question)
                self.speak_and_act(response)
            else:
                time.sleep(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python3 ai_brain.py <interface>")
        sys.exit(1)
        
    brain = AmanBrain(sys.argv[1])
    try:
        brain.run()
    except KeyboardInterrupt:
        print("\n🛑 Отключено")

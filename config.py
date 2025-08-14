import warnings

warnings.filterwarnings("ignore")


class Config:
    # OpenAI Ayarları
    OPENAI_API_KEY = "enter your openai key here"
    OPENAI_MODEL = "gpt-3.5-turbo"
    OPENAI_TIMEOUT = 30
    OPENAI_MAX_TOKENS = 1500
    OPENAI_TEMPERATURE = 0

    # Uygulama Ayarları
    APP_TITLE = "CV - İş İlanı Eşleştirme"
    MAX_TEXT_LENGTH = 3000
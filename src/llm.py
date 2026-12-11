# Patron Singleton: que garantiza que soamente 1 vez se cree la instancia por cada aplicación. 
# Es un patron de diseño de software

from functools import lru_cache # que se cree una sola vez la instncia de chat/embedding

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

from src import config #load_dotenv


@lru_cache(maxsize=1)
def obtener_modelo_chat() -> ChatGoogleGenerativeAI:
    config.verificar_api_key()
    return ChatGoogleGenerativeAI(model=config.MODELO_CHAT)

@lru_cache(maxsize=1)
def obtener_embeddings() -> GoogleGenerativeAIEmbeddings:
    config.verificar_api_key()
    return GoogleGenerativeAIEmbeddings(model=config.MODELO_EMBEDDINGS)




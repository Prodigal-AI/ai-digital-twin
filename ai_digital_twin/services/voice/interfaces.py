from abc import ABC, abstractmethod
from typing import Optional

class STTProvider(ABC):
    @abstractmethod
    async def transcribe(self, audio_data: bytes) -> str:
        pass

class TTSProvider(ABC):
    @abstractmethod
    async def synthesize(self, text: str) -> bytes:
        pass

class VoicePipeline:
    def __init__(self, stt: STTProvider, tts: TTSProvider):
        self.stt = stt
        self.tts = tts

    async def process_input(self, audio_data: bytes) -> str:
        return await self.stt.transcribe(audio_data)
    async def process_output(self, text: str) -> bytes:
        return await self.tts.synthesize(text)

from whisper_live.server import TranscriptionServer

server = TranscriptionServer()
server.run(
    "0.0.0.0",
    port=9090,
    backend="faster_whisper",
    faster_whisper_custom_model_path="./whisper-model",
)
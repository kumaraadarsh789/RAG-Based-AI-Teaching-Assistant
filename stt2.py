import whisper
import json

model = whisper.load_model("small")  # changed from large-v2

result = model.transcribe(
    audio = "audios/1_Introduction To Generative AI.mp3",
    language = "hi",
    task = "translate",
    word_timestamps = False
)

print(result["text"])

with open("output.json", "w") as f:
    json.dump(result, f)  # fixed: result first, f second
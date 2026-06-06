# Converts the videos to mp3
import os
import subprocess

FFMPEG_PATH = r"C:\Users\Aadarsh kumar\anaconda3\Library\bin\ffmpeg.exe"

files = os.listdir("Videos")

for file in files:
    try:
        tutorial_number = file.split(" [")[0].split(" #")[1]
        file_name = file.split(" ｜ ")[0].strip()

        safe_name = "".join(c for c in file_name if c.isalnum() or c in (' ', '-', '_')).strip()

        output_path = f"audios/{tutorial_number}_{safe_name}.mp3"
        print(f"Converting: {tutorial_number} {safe_name}")

        result = subprocess.run(
            [FFMPEG_PATH, "-i", f"Videos/{file}", output_path, "-y"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print("ERROR: " + result.stderr[-300:])
        else:
            print("Done: " + output_path)

    except Exception as e:
        print("Skipped " + file + " : " + str(e))
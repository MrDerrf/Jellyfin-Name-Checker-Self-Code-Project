from pathlib import Path
import re
Video_Extensions = [".mkv", ".mp4", ".avi"]
EPISODE_PATTERN = (r"S(\d{1,2})E(\d{1,2})")
USE_TEST_LIBRARY = True
test_library = {"Movies": "/home/mrderrf/test-library/movies", "TV": "/home/mrderrf/test-library/tv", "Youtube": "/home/mrderrf/test-library/youtube"}
real_library = {"Movies": "/mnt/nas/movies", "TV": "/mnt/nas/tv", "Youtube": "/mnt/nas/youtube"}
if USE_TEST_LIBRARY:
    library = test_library
else:
    library = real_library
for kind, path in library.items():
    print(f"{kind}: {path}")
    if Path(path).exists() == False:
        print(f"{kind}: folder not found at {path}")
        continue
    to_be_corrected = []
    for file in Path(path).rglob("*"):
        if file.suffix.lower() in Video_Extensions:
            if kind == "Movies":
                ending = file.stem[-6:]
                if file.parent == Path(path):
                    to_be_corrected.append((file.name, "not in its own folder"))
                elif file.stem != file.parent.name:
                    to_be_corrected.append((file.name, "folder and file do not share same name"))
                elif not (ending[0] == "(" and ending[-1] == ")" and ending[1:5].isdigit()):
                    to_be_corrected.append((file.name, "file's year label is incorrect or missing"))
            elif kind == "TV":
                match = re.search(EPISODE_PATTERN, file.stem)
                if file.parent.parent.parent != Path(path):
                    to_be_corrected.append((file.name, "not in Show/Season folder"))
                elif not (file.parent.name.startswith("Season ") and file.parent.name[7:].isdigit()):
                    to_be_corrected.append((file.name, "season folder not name 'Season ##"))
                elif not match:
                    to_be_corrected.append((file.name, "season and episode label is incorrect or missing"))
                elif int(match.group(1)) != int(file.parent.name[7:]):
                    to_be_corrected.append((file.name, "file's number and file's season code do not match"))
    for name, problem in to_be_corrected:
        print(f"{name}: {problem}")

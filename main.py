from pathlib import Path
Video_Extensions = [".mkv", ".mp4", ".avi"]
SHOW_LIMIT = None
USE_TEST_LIBRARY = False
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

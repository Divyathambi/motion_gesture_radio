import subprocess

class SpotifyController:

    def __init__(self): 
        self.adb_path = "adb"
        self.package_name = "com.spotify.music"

    def _run_adb(self, *args):

        try: 
            subprocess.run(
                [self.adb_path, *args],
                check=True, 
                capture_output=True,
                text=True,
                timeout=10
            )

            return True

        except (subprocess.CalledProcessError,
                FileNotFoundError,
                subprocess.TimeoutExpired) as error:
            print("ADB error:", error)
            return False

    def open_spotify(self): 
        success = self._run_adb("shell", "monkey", "-p", self.package_name, "1")

        if success: 
            print("spotify launched successfully!")

    def play(self): 
        self._run_adb("shell", "input", "keyevent", "126")
        print("Playing music")

    def pause(self):
        self._run_adb("shell", "input", "keyevent", "127")
        print("Music paused")

    def next_track(self): 
        self._run_adb("shell", "input", "keyevent", "87")
        print("Next track")

    def prev_track(self): 
        self._run_adb("shell", "input", "keyevent", "88")
        print("Previous track")

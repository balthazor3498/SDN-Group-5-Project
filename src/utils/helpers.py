from genericpath import exists
from pathlib import Path
import difflib
from datetime import datetime


    #error return to avoid repeat typing
def eFAIL(error):
    print(f"ERROR: {error}")
    return None

class saveGOround:
    #set the save location and max number of saves to keep
    def __init__(self, backPATH = "backups", maxSAVES = 6):
        self.folder = Path(backPATH)
        self.folder.mkdir(exist_ok=True)
        self.maxSAVES = maxSAVES
    #checks files independant of date and time
    def beyondTIME(self, save):
        if save and save.startswith("! SAVED_AT:"):
            return "\n".join(save.splitlines()[1:]).strip()
        return save.strip() if save else save

    #rotating backups - deletes oldest, updates the name of all saves, and saves the latest save within the slots
    def keepSAVES(self, configTXT):
        if not configTXT or not configTXT.strip():
            return "Backup Failed"
        elif configTXT.strip() == self.anyCHANGE():
            return "No Changes Found - Skipped."
    #log the date and time for saved config in the file
        inTHISmoment = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        datedTXT = f"! SAVED_AT: {inTHISmoment}\n{configTXT}"
    #fill the first avaliable slot
        for i in range(1, self.maxSAVES + 1):
            target = self.folder / f"save_{i}.cfg"
            if not target.exists():
                target.write_text(datedTXT, encoding = "utf-8")
                return f"Saved to save_{i}.cfg"
    #if slots are filled delete oldest add newest
        (self.folder / "save_1.cfg").unlink()

        for i in range(2, self.maxSAVES + 1):
            currentSAVE = self.folder / f"save_{i}.cfg"
            saveSLOT = self.folder / f"save_{i - 1}.cfg"
            currentSAVE.rename(saveSLOT)

        newest = self.folder / f"save_{self.maxSAVES}.cfg"
        newest.write_text(datedTXT, encoding="utf-8")
        return f"Rotated saves: stored in save_{self.maxSAVES}.cfg"
    #returns text from file
    def scrySAVE(self, slot):
        target = self.folder / f"save_{slot}.cfg"
        if target.exists():
            return target.read_text(encoding="utf-8")
        return None
    #lets us pull time for use elsewhere if we want 
    def whenSAVED(self, slot):
        text = self.scrySAVE(slot)
        if text and text.startswith("! SAVED_AT:"):
            return text.splitlines()[0].replace("! SAVED_AT:", "").strip()
        return "Empty"
    #compares two saves - shows what changed
    def sideSIDE(self, elder, junior):
        elderSCROLL = self.beyondTIME(self.scrySAVE(elder))
        juniorSCRAWL = self.beyondTIME(self.scrySAVE(junior))
        if not elderSCROLL or not juniorSCRAWL:
            return ["One of those save slots is empty."]

        theDIFF = difflib.unified_diff(
            elderSCROLL.splitlines(),
            juniorSCRAWL.splitlines(),
            fromfile=f"save_{elder}.cfg",
            tofile=f"save_{junior}.cfg",
            lineterm=""
        )
        return list(theDIFF)
    #checks for any change between the latest saved config and the current config of the router
    def anyCHANGE(self):
        for i in range(self.maxSAVES, 0, -1):
            latest = self.scrySAVE(i)
            if latest is not None:
                return self.beyondTIME(latest)
        return None
    #
    def numSAVES(self):
        num = 0
        for i in range(1, self.maxSAVES + 1):
            if (self.folder / f"save_{i}.cfg").exists():
                num += 1
        return num

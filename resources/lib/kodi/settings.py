class Settings:

    AUDIO_FORMATS = {
        "0": "aac_160k",
        "1": "aac_96k",
    }

    APIV2_LOCALE = {
        "auto": "0",
        "disabled": "1"
    }

    def __init__(self, addon):
        self.addon = addon

    def get(self, id):
        return self.addon.getSetting(id)

    def set(self, id, value):
        return self.addon.setSetting(id, value)

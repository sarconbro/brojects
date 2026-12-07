"""In depth: the perfect function – convert GMT+0 to GMT+4 (Term 1, week 4)."""


def time_string_split(time_string):
    # time_string in hours (int) und minutes (str) zerlegen
    time_split = time_string.split(":")
    return int(time_split[0]), time_split[1]


def add_hours_to_gmt4(h):
    # GMT+0 zu GMT+4 durch Addition zu hours (int);
    # modulo 24 wegen 24h-Format beim Sprung über Mitternacht
    return (h + 4) % 24


def convert_to_gmt_plus_4(time_str):
    # Hauptfunktion, kombiniert die beiden Funktionen oben
    hours, minutes = time_string_split(time_str)  # hours (int), minutes (str)
    new_hours = add_hours_to_gmt4(hours)          # new_hours (int)
    # GMT+4 als str; zfill(2) füllt einstellige Stunden mit 0 auf: "02:34"
    return f"{str(new_hours).zfill(2)}:{minutes}"


print(convert_to_gmt_plus_4("14:34"))
print(convert_to_gmt_plus_4("22:34"))

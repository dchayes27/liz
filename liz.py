from midiutil import MIDIFile

# Create MIDI file setup
midi = MIDIFile(1)
track = 0
time = 0

midi.addTrackName(track, time, "Liz's Lullaby")
midi.addTempo(track, time, 72)  # Gentle tempo
midi.addProgramChange(track, 0, time, 0)  # Acoustic Grand Piano

# Musical parameters
key = 60  # C4 (Middle C)
volume = 60  # Soft volume for lullaby

# Song structure with lyrics and notes (pitch, duration)
song = [
    # Verse 1
    ("Hush now, Liz, the moon is high", [(key, 1), (key+4, 1), (key+7, 2)]),
    ("Stars are twinkling in the sky", [(key+7, 0.5), (key+7, 0.5), (key+5, 1), (key+4, 1)]),
    ("Close your eyes, don't make a sound", [(key+2, 2), (key, 2)]),
    ("Dream of joy that wraps around", [(key, 1), (key+2, 1), (key+4, 2)]),
    
    # Chorus
    ("Lulla-bye, Liz, sleep so tight", [(key+4, 2), (key+7, 2)]),
    ("Under the blanket of night", [(key+7, 1), (key+5, 1), (key+4, 1), (key+2, 1)]),
    ("Angels guard you till the dawn", [(key, 2), (key+4, 2)]),
    ("In your dreams, you'll find no storm", [(key+4, 1), (key+2, 1), (key, 2)]),
    
    # Verse 2
    ("Soft the wind, it sings to you", [(key, 1), (key+4, 1), (key+7, 2)]),
    ("Whisp'ring tales of morning dew", [(key+7, 0.5), (key+7, 0.5), (key+5, 1), (key+4, 1)]),
    ("Rest your head, my precious child", [(key+2, 2), (key, 2)]),
    ("In this slumber, sweet and mild", [(key, 1), (key+2, 1), (key+4, 2)])
]

# Add notes and lyrics to the track
current_time = 0
for lyric, notes in song:
    # Add text event for lyrics
    midi.addText(track, current_time, lyric)
    
    # Add notes
    for pitch, duration in notes:
        midi.addNote(track, 0, pitch, current_time, duration, volume)
        current_time += duration

# Save the MIDI file
with open("lullaby_for_liz.mid", "wb") as output_file:
    midi.writeFile(output_file)

print("Lullaby created: lullaby_for_liz.mid")
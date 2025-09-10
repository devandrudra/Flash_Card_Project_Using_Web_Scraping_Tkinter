import pandas as pd
from deep_translator import GoogleTranslator

# Load CSV containing Hindi words
df = pd.read_csv("hindi_frequency_list.csv")

meanings = []
for i, word in enumerate(df['HindiWord']):  # cleaner loop with enumerate
    try:
        meaning = GoogleTranslator(source="hi", target="en").translate(word)
        print(f"{i}: {word} → {meaning}")
        meanings.append(meaning)
    except Exception as e:
        print(f"⚠️ Error translating {word}: {e}")
        meanings.append("N/A")

# Add translations to DataFrame
df["English"] = meanings

# Save updated CSV
df.to_csv("Hindi_Eng_Word.csv", index=False, encoding="utf-8-sig")

print("✅ Translation complete!")
print(f"Total words translated: {len(meanings)}")

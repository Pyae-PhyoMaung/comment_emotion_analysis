import pandas as pd
from transformers import pipeline

# --- CONFIGURATION ---
INPUT_FILE = "first_3000.csv"  # သင့်ရဲ့ ဒေတာဖိုင်အမည်
OUTPUT_FILE = "myanmar_emotion_labeled_dataset.csv"

# Emotion Category ၇ ခု သတ်မှတ်ခြင်း
EMOTIONS = ["happy", "sad", "angry", "fear", "surprise", "disgust", "neutral"]

def ai_labeling():
    print("Loading AI Model (facebook/bart-large-mnli)... This may take a few minutes.")
    # Zero-shot classification model ကို အသုံးပြုခြင်း
    classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

    try:
        # CSV ဖတ်ခြင်း
        df = pd.read_csv(INPUT_FILE, encoding='utf-8-sig')
        
        # Column အမည်ကို 'comment_text' လို့ ယူဆပါမယ်
        col = df.columns[0]
        
        results = []
        total = len(df)

        print(f"Starting to label {total} comments...")

        for index, row in df.iterrows():
            text = str(row[col])
            
            if len(text.strip()) < 5:
                results.append("Neutral")
                continue

            # AI က Emotion ခွဲခြားခြင်း
            output = classifier(text, candidate_labels=EMOTIONS)
            
            # ရလဒ်ထဲက ရမှတ်အများဆုံး (Score အမြင့်ဆုံး) Label ကို ယူမယ်
            best_label = output['labels'][0]
            results.append(best_label)

            if (index + 1) % 10 == 0:
                print(f"Processed {index + 1}/{total} comments...")

        # Label အသစ်ကို Column တစ်ခုအနေနဲ့ ထည့်မယ်
        df['emotion_label'] = results
        
        # ရလဒ်ကို သိမ်းဆည်းခြင်း
        df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8-sig')
        
        print("-" * 30)
        print(f"Success! Labeled dataset saved as: {OUTPUT_FILE}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    ai_labeling()
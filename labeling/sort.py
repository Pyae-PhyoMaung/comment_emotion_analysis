import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- CONFIGURATION ---
INPUT_FILE = "myanmar_emotion_labeled_dataset.csv"
OUTPUT_CLEAN_CSV = "sorted_emotion_dataset.csv"

def visualize_and_sort():
    try:
        # ၁။ CSV ဖတ်ခြင်း
        df = pd.read_csv(INPUT_FILE, encoding='utf-8-sig')
        
        # ၂။ Sorting စီခြင်း (Happy ကနေ Neutral အထိ သတ်မှတ်ချက်အတိုင်း)
        # Category order သတ်မှတ်မယ်
        emotion_order = ["Happy", "Sad", "Angry", "Fear", "Surprise", "Disgust", "Neutral"]
        df['emotion_label'] = pd.Categorical(df['emotion_label'], categories=emotion_order, ordered=True)
        
        # Emotion အလိုက် စီပြီး အသစ်ပြန်သိမ်းမယ်
        df_sorted = df.sort_values(by='emotion_label')
        df_sorted.to_csv(OUTPUT_CLEAN_CSV, index=False, encoding='utf-8-sig')
        print(f"Sorted data saved to: {OUTPUT_CLEAN_CSV}")

        # ၃။ Visualization (Graphs)
        sns.set_theme(style="whitegrid")
        plt.figure(figsize=(12, 6))

        # --- Bar Chart ---
        plt.subplot(1, 2, 1)
        ax = sns.countplot(x='emotion_label', data=df, order=emotion_order, palette="viridis")
        plt.title("Number of Comments per Emotion")
        plt.xticks(rotation=45)

        # --- Pie Chart ---
        plt.subplot(1, 2, 2)
        counts = df['emotion_label'].value_counts().reindex(emotion_order).fillna(0)
        plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("viridis", 7))
        plt.title("Emotion Distribution Percentage")

        plt.tight_layout()
        plt.savefig("emotion_visualization.png") # ပုံအဖြစ် သိမ်းမယ်
        print("Visualization saved as: emotion_visualization.png")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    visualize_and_sort()
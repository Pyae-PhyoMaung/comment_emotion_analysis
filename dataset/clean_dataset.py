import pandas as pd
import re
import sys

def clean_social_dataset(file_path, column_name, output_file):
    try:
        # CSV ဖတ်တဲ့နေရာမှာ အမှားနည်းအောင် engine='python' ပြောင်းပြီး 
        # on_bad_lines='skip' ထည့်လိုက်ပါမယ် (Error တက်တဲ့ line တွေကို ကျော်သွားဖို့)
        df = pd.read_csv(
            file_path, 
            on_bad_lines='skip', 
            engine='python', 
            encoding='utf-8-sig'
        )
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return

    # Time format regex (21m, 1h, etc.)
    time_regex = r'^\d+[mhdw]$|^\d+\s+min$'
    
    # Emoji & Symbols removal logic
    def remove_emojis(text):
        if not isinstance(text, str):
            return ""
        # English, Myanmar Unicode range တွေကို ချန်ပြီး ကျန်တဲ့ special symbols/emojis တွေကို ရှင်းမယ်
        return re.sub(r'[^\x00-\x7F\u1000-\u109F\uAA60-\uAA7F\s.,!?-]+', '', text)

    def is_pure_english(text):
        # English characters သီးသန့် ဟုတ်မဟုတ်စစ်
        return bool(re.match(r'^[A-Za-z0-9\s.,!?-]+$', text))

    def process_and_filter(text):
        if pd.isna(text):
            return True
        
        # 1. Emoji clean လုပ်မယ်
        raw_text = str(text)
        cleaned_text = remove_emojis(raw_text).strip()
        
        # စာသားလုံးဝ မကျန်တော့ရင် ဖျက်မယ်
        if not cleaned_text:
            return True
        
        # 2. "Reply" သီးသန့်ဖြစ်နေရင် ဖျက်မယ်
        if cleaned_text.lower() == 'reply':
            return True
        
        # 3. Time format (21m, 1h) ဖျက်မယ်
        if re.match(time_regex, cleaned_text, re.IGNORECASE):
            return True
        
        # 4. English Name (Length < 20 & Pure English) ဖျက်မယ်
        if len(cleaned_text) < 20:
            # Exception: RIP ကိုတော့ ချန်ထားမယ်
            if "RIP" in cleaned_text.upper():
                return False
            # English သီးသန့်ဆိုရင် ဖျက်မယ်
            if is_pure_english(cleaned_text):
                return True
            
        return False

    # Column ရှိမရှိ စစ်မယ်
    if column_name not in df.columns:
        print(f"Error: Column '{column_name}' not found. Available columns are: {df.columns.tolist()}")
        return

    # Filter out rows
    mask = df[column_name].apply(process_and_filter)
    cleaned_df = df[~mask].copy()
    
    # Final cleanup for remaining rows
    cleaned_df[column_name] = cleaned_df[column_name].apply(remove_emojis)
    
    # ရလဒ် သိမ်းမယ်
    cleaned_df.to_csv(output_file, index=False, encoding='utf-8-sig')
    
    print("-" * 30)
    print(f"Original Rows: {len(df)}")
    print(f"Cleaned Rows: {len(cleaned_df)}")
    print(f"Successfully saved to: {output_file}")
    print("-" * 30)

# Run
if __name__ == "__main__":
    clean_social_dataset('emotion_dataset.csv', 'text', 'cleaned_data.csv')
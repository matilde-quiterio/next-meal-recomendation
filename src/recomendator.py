import panda as pd

class IARecommendator:
    def __init__(self, caminho_dados):
        print("[IA] Loading database.")
        self.df = pd.read_csv(caminho_dados)
        print("[IA] Success - {len(self.df)} foods loaded.")

    def recommend_protein(self, min_protein):
        valid_options = self.df[self.df['protein'] >= min_protein]

        if valid_options.empty:
            return None
        
        ideal_meal = valid_options.sort_value(by='protein', ascending=False).iloc[0]
        
        return ideal_meal
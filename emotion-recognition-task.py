import tkinter as tk
import random
import time
import numpy as np

class EmotionRecognitionTask:
    def __init__(self, master, trials=10):
        self.master = master
        self.trials = trials
        self.current_trial = 0
        self.results = []

        # Simple emoji faces to represent emotions
        self.emotions = {
            "Happy": "😊",
            "Sad": "😢",
            "Angry": "😠",
            "Surprised": "😲"
        }

        self.label = tk.Label(master, text="", font=("Arial", 100))
        self.label.pack(pady=50)

        self.buttons_frame = tk.Frame(master)
        self.buttons_frame.pack()

        for emotion in self.emotions.keys():
            btn = tk.Button(self.buttons_frame, text=emotion, width=10, height=2,
                            command=lambda e=emotion: self.record_response(e))
            btn.pack(side="left", padx=10, pady=20)

        self.next_trial()

    def generate_synthetic_eeg(self, length=100):
        t = np.linspace(0, 1, length)
        signal = np.sin(2 * np.pi * 10 * t) + 0.5 * np.random.randn(length)
        return signal

    def next_trial(self):
        if self.current_trial < self.trials:
            self.current_emotion = random.choice(list(self.emotions.keys()))
            self.label.config(text=self.emotions[self.current_emotion])
            self.start_time = time.time()
            self.current_eeg = self.generate_synthetic_eeg()
        else:
            self.show_results()

    def record_response(self, clicked_emotion):
        reaction_time = time.time() - self.start_time
        correct = clicked_emotion == self.current_emotion
        self.results.append({
            "trial": self.current_trial + 1,
            "shown_emotion": self.current_emotion,
            "clicked_emotion": clicked_emotion,
            "correct": correct,
            "reaction_time": reaction_time,
            "eeg_signal": self.current_eeg.tolist()
        })
        self.current_trial += 1
        self.next_trial()

    def show_results(self):
        self.label.config(text="Task Complete!")
        for widget in self.buttons_frame.winfo_children():
            widget.config(state="disabled")
        print("Trial | Shown Emotion | Clicked Emotion | Correct | Reaction Time")
        for r in self.results:
            print(f"{r['trial']} | {r['shown_emotion']} | {r['clicked_emotion']} | {r['correct']} | {r['reaction_time']:.3f}s")
        print("\nSynthetic EEG data for each trial is available in 'eeg_signal' field.")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Emotion Recognition Task")
    app = EmotionRecognitionTask(root)
    root.mainloop()

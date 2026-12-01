import numpy as np

def roll_dice_simulate(num_rolls):
    
    dice= np.random.randint(1, 7, size=(num_rolls,))

    dice_counts = np.bincount(dice)[1:]

    print("Số lần xuất hiện của từng mặt xúc xắc (1-6):")
    for i, count in enumerate(dice_counts, start=1):
        print(f"Face {i}: {count} times")


    dice_probabilities = dice_counts / num_rolls

    print("Xác suất xuất hiện của từng mặt xúc xắc (1-6):")
    for i, prob in enumerate(dice_probabilities, start=1):
        print(f"Face {i}: {prob:.4f}")

roll_dice_simulate(10000)
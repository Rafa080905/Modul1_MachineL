import matplotlib.pyplot as plt

# isi dengan hasil training kamu
epochs = [1,2,3,4,5,6]

loss = [4.12,3.45,3.01,2.74,2.40,2.20]

accuracy = [0.18,0.27,0.36,0.44,0.50,0.55]

plt.figure(figsize=(10,4))

# grafik loss
plt.subplot(1,2,1)
plt.plot(epochs,loss,marker='o')
plt.title("Loss vs Epoch")
plt.xlabel("Epoch")
plt.ylabel("Loss")

# grafik accuracy
plt.subplot(1,2,2)
plt.plot(epochs,accuracy,marker='o')
plt.title("Accuracy vs Epoch")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")

plt.tight_layout()
plt.show()
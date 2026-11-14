from src.ml_model import train_bfss_model

model, accuracy = train_bfss_model()

print("Decision Tree trained successfully!")
print("Test accuracy:", accuracy, "%")
print("Learned classes:", model.classes_)
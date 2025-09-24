
import os
import numpy as np
import torch
import glob
import torch.nn as nn
from torch.utils.data import DataLoader
import torch.optim as optim
from torch.autograd import Variable
import torchvision
from torchvision import datasets, models, transforms
from torch.optim import lr_scheduler

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

test_path = '/content/drive/MyDrive/Colab Notebooks/Task_2B/testing'
train_path = '/content/drive/MyDrive/Colab Notebooks/Task_2B/training'

#Transforms
transformer=transforms.Compose([
    transforms.RandomResizedCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.486,0.456,0.406], std=[0.229,0.224,0.225])
])

batch_size = 8

train_loader=DataLoader(
    torchvision.datasets.ImageFolder(train_path,transform=transformer),
    batch_size=batch_size, shuffle=True
)
test_loader=DataLoader(
    torchvision.datasets.ImageFolder(test_path,transform=transformer),
    batch_size=1, shuffle=True
)

model = models.resnet18(pretrained=True)
num_ftrs = model.fc.in_features
model.fc = nn.Linear(num_ftrs, 5)
model = model.to(device)

# Hyper-parameters
num_epochs = 5
batch_size = 8
learning_rate = 0.001

#Optmizer and loss function
optimizer = optim.Adam(model.fc.parameters(), lr=0.001)
loss_function=nn.CrossEntropyLoss()

n_total_steps = len(train_loader)
for epoch in range(num_epochs):
    total_loss = 0
    for i, (images, labels) in enumerate(train_loader):

        images = images.to(device)
        labels = labels.to(device)

        # Forward pass
        outputs = model(images)
        loss=loss_function(outputs,labels)

        # Backward and optimize
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()
    print(f"Epoch {epoch+1}/{num_epochs}, Loss: {total_loss:.4f}")
print('Finished Training')

model.eval()

test_accuracy=0.0
test_count=len(test_loader)

for i, (images,labels) in enumerate(test_loader):
  if torch.cuda.is_available():
    images=Variable(images.cuda())
    labels=Variable(labels.cuda())

  outputs=model(images)
  _,prediction=torch.max(outputs.data,1)
  test_accuracy+=int(torch.sum(prediction==labels.data))

test_accuracy=test_accuracy/test_count

print(test_accuracy)

torch.save(model.state_dict(), 'trained_model.pth')
# AI snake game

<img width="596" height="600" alt="image" src="https://github.com/user-attachments/assets/af9c4ce6-0442-4ca9-8872-7025883dd8bf" />


this is a simple ML model that trains to get the best score in snake game

## How to use

enter this link

<https://github.com/zezo386/snake-AI>

then find the release link and download the executable (.exe)

then run it and enter the preset that you want

if you want to use the default preset just press enter

the model will start training

it will show you a debug statment after each generation finishes and what their best and their average was

at the end after the it finishes training

the best model so far will play a game of snake

## Features

### the neural network

to implement this i used a hand-made neural network

i started with the neurons and made the two types of neurons which are

1- linear -> these calculate and give the answer that can be positive or negative

2- ReLu -> these operate like the linear but if the number is negative it gives a 0

i used these two types for layers in the model

### snake enviroment

made a simple snake game with alot of enviroment variables to give to the model so it can predict better

the game itself was made using pure python and also added a way to present them using pygame

### The model

the model it self is a neural network consisting of an input layer (9 inputs), 2 hidden layers (16 neurons each) and an output layer (3 neurons) and trained it using generational selection where i make alot of random weights and try each and pick the fittest then i make alot of weights that are really near his to finally come up with the best model

### multiprocessing

to make the code run faster i used multiprocessing to divide the work amoung the cpu cores instead of relying on only one core

### randomness

every new run and each new game is always random with 100 million possibilities

## How to clone

just use this command

`git clone https://github.com/zezo386/snake-AI`

## Contributers

This is made by *ZIAD ELHUSINY*

the *GOAT OF PROGRAMMING*

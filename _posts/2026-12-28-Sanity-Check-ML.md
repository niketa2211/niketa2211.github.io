---
layout: post
title: "Sanity Check on ML Concepts"
date: 2026-12-28
---

## TOPIC COVERED SO FAR
1. linear regression
2. logistic regression
3. classification
*. Hyperparameters

**Question**:- Why are linear and logistic regression algorithms, termed as such?

### LINEAR REGRESSION
This algorithm, is used to predict outcomes, for a given dataset. The model, 'learns' to 'predict' a label for a given feature. Here, the feature is an independent variable
the label is the dependent variable. Following is the mathematical relation between the feature and the label:-
                                    **y<sub>p</sub>(label) = w<sub>1</sub>x + b**
                                     where:- 
                                     x is the feature
                                     b is the bias -> the threshold of the model
                                     w<sub>1<sub> is the "weight" -> the value of this indicates, how "impactful" this feature is.
The equation can be modified to include more parameters or features and corresponding weights. In context of using this in supervised learning, we will next see, how error is calculated, defining various, error scores:-
         1. **L<sub>1</sub>** :- Σ |y<sub>p</sub> - y|
              where:- y<sub>p</sub> -> the predicted value
                      y -> actual value (form labeled dataset)
         2. **L<sub>2</sub>** :- Σ |y<sub>p</sub> - y|<sup>2</sup>
         3. **MAE (Mean Absolute Error)** :- 1/N {Σ |y<sub>p</sub> - y|}
              where:- N -> no. of data points
         4. **MSE (Mean Squared Error)** :- 1/N {|y<sub>p</sub> - y|<sup>2</sup>}
         5. **RMSE (Root Mean Squared Error)** :- 1/N √{Σ |y<sub>p</sub> - y|<sup>2</sup>}

**Question**:- When is each loss, function used, why?

**HOW DOES THE MODEL UPDATE IT'S VALUE / LEARN? - GRADIENT DECSENT**
Goal of training is finding the appropriate values for the weights and biases, so that the model produces accurate predictions. This notion of 'how accurate a prediction is' can be used to find the intuition behind minimizing
the loss function, after all, the smaller, the difference between the predicted and actual value, the more accurate the model.
      *UPDATE SCHEME* :-  w (random value) -> y<sub>p</sub>(predicted value) -> \lambda (gradient) -> w' = w-\lambda (w*l)

  **\lambda** :- this is the gradient of descent for the loss function (let's us know which direction to move in to reach the valley/bottom of the loss function.
   this can be calculated by taking the partial derivative of the MSE equation, w.r.t, the weight and bias, separately,, of determing corresponding updated value.  
  *NOTE* - for both weights and biases, this is a sufficient update method.
      
**Question**:- Is the learning rate, integrated into the formula in the way described above?

### LOGISTIC REGRESSION
This algorithm is used to generate probability distributions. Our focus is on it's implementation in classification problems, but let us discuss, this method in isolation first.
We know, how various features are used to generate a label, but that value is often not suitable to be deemed a probability, many of which might be <0 or >1.
So, to solve this we use logistical curves, here we use a sigmoid curve F(x):-
                          **P(x) = 1/(1+e<sup>-z</sup>)**
                          z = w<sub>1/<sub>x<sub>1/<sub> +...+  w<sub>n/<sub>x<sub>n/<sub> + b
    *This ensures, the output of the logistic regression model is always a value suitable to be a probability.
**TRAINING PROCESS**:-
     random value -> predict -> penelaty -> update -> repeat
**PENELTY/ LOSS**:-
Let us define and understand log loss, the metric of error in a logistic regression model:-
                    **L = -{qlnp + (1-q)ln(1-p)}**
                    where, q is the actual probability
                           p is the predicted probability
We want the log loss function heavily penalize the model for confidently wrong predictions vice versa for correct or close to correct predictions. 
Here,  L ={ -lnp if q=1
          { -ln(1-p) if q=0
The formula, the binary case of **cross entropy** between the true prediction and model's prediction.
NOTE:- **UPDATE STILL HAPPENS USING GRADIENT DESCENT BUT OF THE LOG LOSS FUNCTION INSTEAD**

**ENTROPY** :- This can be defined as the information content of a particular observation or probability. Let us take the example of a ranking the effectiveness of a particular guess


                        

     




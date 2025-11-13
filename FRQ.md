# Homework 04 - Free Response Questions

## Part 1

### Greedy

The greedy searches stay on topic, but they're very susceptible to repetition, not creative, and don't always make a lot of sense due to those reasons. This makes sense, because the greedy algorithm has no protection from falling into a loop, and no randomness mixed in to create variation. The most probable word is _always_ chosen.

### Sampling

Sampling creates much more variation and less repetition than greedy searches, but it is prone to being incoherent. There is always the chance that the next word will be one of the very improbable options, and it will pull the entire sentence/story off track. It also messes with the fluency of the response.

## Part 2

### Top-K

Top-K responses have more of the variation and less repetition due to their similarity to sampling, but remove the option of picking one of the very-improbable options (assuming k is less than the number of "probable" words). I chose a somewhat low K I believe, so I still see some repetition, but the fact that this is a hyperparameter I can change is very helpful. For example, if I made it top-k, it would be like a greedy search, and if it was extremely high, we approach a sampling method of selection.

### Top-P

In Top-P, we get similar benefits to Top-K in terms of landing somewhere between greedy and sampling, but we can deal with certain edge cases better. For example, when there is the real chance for creativity (many similar-probability words, like a noun), all of those options can be open instead of the top-k. Or when there is one word that dominates due to its obviousness, it could be ensured by a well-tuned top-p model. I chose a pretty high p, so my responses give a good amount of creativity while remaining pretty coherent, at least compared to the sampling response.

## Part 3

### Selected Features

| Feature     | Description                                 | Why I selected it                           |
| ----------- | ------------------------------------------- | ------------------------------------------- |
| Coherence   | Stays on track, makes logical sense         | Tracks relevance of response                |
| Creativity  | Varied and novel responses                  | Necessary to create unpredictable responses |
| Repetition  | Answer contains repetition                  | A common issue I saw, worth tracking        |
| Specificity | Answer references specific ideas or details | Necessary for interesting stories           |
| Fluency     | Fluency and grammar of answer               | Any good model should have this             |

### Qualitative Report

| Temp | k   | Coherence | Creativity | Repetition | Specificity | Fluency |
| ---- | --- | --------- | ---------- | ---------- | ----------- | ------- |
| 0.7  | 10  | ✓✓        | XX         | ✓          | X           | ✓       |
| 1.0  | 10  | ✓         | X          | ✓          | X           | ✓       |
| 1.3  | 10  | ✓         | ✓          | X          | ✓           | ~✓      |
| 0.7  | 20  | ✓         | X          | ✓          | ✓           | ✓       |
| 1.0  | 20  | ✓         | ✓          | ✓          | ✓           | ✓       |
| 1.3  | 20  | X         | ✓          | X          | ✓           | ~✓      |
| 0.7  | 50  | X         | ✓          | X          | ✓           | ✓       |
| 1.0  | 50  | X         | ✓          | X          | ✓           | ✓       |
| 1.3  | 50  | X         | ✓          | X          | ✓           | ~✓      |

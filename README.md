# When is Capital Bikeshare busiest?

On workdays in Washington, D.C., bike rentals averaged 477 at 8 a.m. and 525 at 5 p.m. On weekends and holidays, demand peaked at 1 p.m. with an average of 373 rentals.

For our NJIT graduate project, I used Python and pandas to check 17,379 hourly records from 2011 and 2012. I trained a Random Forest with scikit-learn to identify busy hours from calendar data and observed weather. My teammates built the other three models.

[Compare demand by hour](https://jonathancapalbo.me/bike-sharing.html#hourly) · [See the Python model](bike_sharing_random_forest.py)

## What the model missed

My model correctly classified 3,177 of 3,476 test hours (**91.40% accuracy**). It identified 1,970 of 2,174 busy hours, missed 204 and raised 95 false alarms. At 5 p.m., it caught 135 of 136 busy hours.

| Actual demand | Predicted 130 rentals or fewer | Predicted over 130 |
| --- | ---: | ---: |
| 130 rentals or fewer | 1,207 | 95 |
| Over 130 rentals | 204 | 1,970 |

The model caught 90.62% of busy hours (recall). Of the hours it flagged as busy, 95.40% actually were (precision). The F1 score for busy hours was 92.95%.

Logistic regression missed 91 busy hours but raised 249 false alarms. If a missed rush costs twice as much as a false alarm, logistic regression costs less on this test set. [Try different costs for all four models](https://jonathancapalbo.me/bike-sharing.html#costs).

## How we resolved a mismatch

A teammate counted 1,698 busy hours in the test data, while I counted 2,174. Before we compared models, I walked through the two rules our team had agreed on.

1. Sort the records by date and hour. Use the first 13,903 hours for training and reserve the last 20% (3,476 hours) for testing.
2. Use the training median of 130 rentals as the cutoff. An hour with exactly 130 rentals stays in the lower-demand group.

My teammate updated the code. I checked both results and confirmed that we each counted 2,174 hours with more than 130 rentals.

## How I tested it

I checked for duplicate hours and verified that casual and registered rentals added up to the total in each row. I excluded all three counts from the model inputs because the total would reveal the answer.

I compared eight combinations of settings across three 60-day validation periods within the training data, leaving a day between training and validation. I used F2 to give more weight to catching busy hours. The selected model used 400 trees.

The weather inputs describe what happened during each hour. Before using this for scheduling, I’d test forecasts available to crews ahead of time. The records cover the whole system, so I’d also need station inventories to decide where to move bikes.

## Run the analysis

Download the [UCI Bike Sharing dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset). Extract `hour.csv` next to the Python script. In a fresh Python environment, run these commands from the repository folder.

```sh
python -m pip install -r bike_requirements.txt
python bike_sharing_random_forest.py
```

I used Python 3.14.7 and the [listed package versions](bike_requirements.txt). The script calculates peak hours across all observed dates. It reports the mean validation F2 score for the selected settings and compares both forests on the reserved test hours. The confusion matrix and the 5 p.m. count use the tuned model. The [team comparison](https://jonathancapalbo.me/bike-sharing.html#models) includes the other models.

Run `python -m unittest -v` to check the hourly calculations on small examples without downloading the dataset or training a model.

I used H. Fanaee-T’s [Bike Sharing](https://doi.org/10.24432/C5W894) dataset (2013) from the UCI Machine Learning Repository, available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

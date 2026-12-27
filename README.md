# When is Capital Bikeshare busiest?

On workdays in Washington, D.C., bike rentals averaged 477 at 8 a.m. and 525 at 5 p.m. On weekends and holidays, the peak came at 1 p.m. I trained a Random Forest to identify busy hours using calendar and weather data from 2011 and 2012.

[Compare demand by hour](https://jonathancapalbo.me/bike-sharing.html#hourly) · [See the Python model](bike_sharing_random_forest.py)

## What the model missed

The model identified 1,970 of the 2,174 busy hours in the test period. It missed 204 and raised 95 false alarms. Across all 3,476 test hours, accuracy was **91.40%** and the F1 score for busy hours was **92.95%**.

| Actual demand | Predicted 130 rentals or fewer | Predicted over 130 |
| --- | ---: | ---: |
| 130 rentals or fewer | 1,207 | 95 |
| Over 130 rentals | 204 | 1,970 |

My teammates tested three other models on the same hours. Logistic regression missed only 91 busy hours but raised 249 false alarms. If a missed rush costs twice as much as a false alarm, logistic regression costs less on this test set. [Try different costs for all four models](https://jonathancapalbo.me/bike-sharing.html#costs).

## How I tested it

I sorted the 17,379 observations by time and held out the last 3,476. The median in the training period was 130 rentals per hour, so I counted an hour as busy when rentals exceeded 130. I excluded the total and the two rider counts that add up to it.

I compared eight settings across three 60-day validation periods, leaving a day between training and validation. I used F2 to give more weight to catching busy hours. The selected model used 400 trees.

The weather inputs describe what happened during each hour. Before using this for scheduling, I’d test forecasts available to crews ahead of time. The records cover the whole system, so I’d also need station inventories to decide where to move bikes.

## Run the analysis

Download the [UCI Bike Sharing dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset). Extract `hour.csv` next to the Python script. In a fresh Python environment, run these commands from the repository folder.

```sh
python -m pip install -r bike_requirements.txt
python bike_sharing_random_forest.py
```

I used Python 3.14.7 and the [listed package versions](bike_requirements.txt). The script prints scores for the baseline and tuned Random Forests, the selected settings and the test counts above. The [team comparison](https://jonathancapalbo.me/bike-sharing.html#models) includes the other models.

I used H. Fanaee-T’s [Bike Sharing](https://doi.org/10.24432/C5W894) dataset (2013) from the UCI Machine Learning Repository, available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

# Statistical Forecasting Interview Add-On for Quantitative Power Analyst Prep

## Descriptive Statistics

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Mean | Average value across observations. | To summarize a typical level. | Average RT price by node. | `Series.mean()` | I use the mean for a first-pass view of level, but I pair it with quantiles when spikes matter. |
| Median | Middle value after sorting. | When spikes may distort the average. | Median DA/RT spread. | `Series.median()` | The median is useful when I want a robust sense of the center without spike distortion. |
| Standard deviation | Typical spread around the average. | To summarize volatility. | Spread volatility by node. | `Series.std()` | Standard deviation gives me a direct sense of how volatile the series is. |
| Variance | Squared dispersion around the average. | When discussing dispersion mathematically. | Variance of forecast error. | `Series.var()` | Variance is less intuitive than standard deviation, but it is still a core dispersion measure. |
| Quantiles | Cut points in the distribution. | To understand tails and extremes. | 95th and 99th percentile RT prices. | `Series.quantile()` | Quantiles help me talk about tail risk rather than only average behavior. |
| Correlation | Standardized co-movement between variables. | For quick directional checks. | Load vs RT price. | `Series.corr()` | Correlation is a useful first look, but not proof of causation. |
| Covariance | Raw co-movement in original units. | For understanding direction of movement. | Load vs price covariance. | `Series.cov()` | Covariance shows whether variables move together, though correlation is easier to compare. |
| Z-score | Number of standard deviations from the mean. | For quick anomaly screening. | Forecast-error outliers. | arithmetic with `mean()` and `std()` | I use z-scores as a fast anomaly screen, then verify whether the event is truly abnormal. |
| Skew | Asymmetry of the distribution. | To detect heavy right or left tails. | Positive skew in RT price due to spikes. | `Series.skew()` | Skew helps me explain why average price can hide important tail behavior. |

## Linear Regression

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Linear regression | Predicts a continuous target using a weighted sum of features. | As a transparent baseline. | Predict RT price from load, temp, outages, fuel, congestion. | `LinearRegression()` | I like linear regression as a transparent benchmark because it is easy to explain and fast to validate. |
| Coefficients | Feature weights in the linear model. | To discuss directional relationships. | Congestion coefficient on RT price. | `.coef_` | Coefficients give a directional interpretation, but I watch for multicollinearity. |
| Residuals | Actual minus predicted values. | To inspect missed structure or bias. | Missed price spikes. | arithmetic after prediction | Residual analysis helps me see where the model systematically misses. |
| R-squared | Share of variance explained. | As one summary metric. | Fit quality on RT price. | `.score()` | R-squared is context, but I care more about out-of-sample accuracy and regime performance. |
| MAE | Average absolute error. | When interpretability matters. | Average dollar-per-MWh miss. | `mean_absolute_error` | MAE is easy to communicate because it stays in the original units. |
| RMSE | Root mean squared error. | When large misses matter more. | Scarcity-hour penalty awareness. | `mean_squared_error` then square root | RMSE highlights whether the model has a problem with big misses. |

## Regularized Regression

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Ridge | Linear regression with coefficient shrinkage. | When features are correlated. | Load, temp, wind, and solar moving together. | `Ridge()` | Ridge helps stabilize a linear model when predictors overlap. |
| Lasso | Linear regression that can shrink some coefficients to zero. | When you want a simpler feature set. | Many market drivers with redundancy. | `Lasso()` | Lasso can act like lightweight feature selection while staying in a linear framework. |

## Classification

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Logistic regression | Predicts event probability. | When the target is binary. | Probability spread exceeds $25/MWh. | `LogisticRegression()` | Logistic regression is a clean starting point for event-style market questions. |
| Confusion matrix | Counts true/false positives and negatives. | To inspect event prediction quality. | Spike call hit/miss table. | `confusion_matrix` | The confusion matrix shows whether I am missing events or over-calling them. |
| Precision | Share of predicted positives that were correct. | When false positives are costly. | Spike alerts sent to traders. | `precision_score` | Precision tells me whether my positive calls are trustworthy. |
| Recall | Share of actual positives detected. | When missing events is costly. | Catching true scarcity events. | `recall_score` | Recall tells me whether I am capturing the important events. |
| ROC-AUC | Threshold-free ranking metric. | To judge probability ranking. | Ranking spike risk by hour. | `roc_auc_score` | ROC-AUC tells me how well the model separates higher-risk hours from lower-risk ones. |

## Time-Series and Forecasting

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Lag features | Prior values used as predictors. | When the series has memory or seasonality. | `lag_24`, `lag_168` for RT price. | `groupby().shift()` | Seasonal lag features are often strong baselines in hourly power data. |
| Rolling mean | Average over a recent window. | To smooth noisy series. | `rolling_24`, `rolling_168` load or price. | `rolling().mean()` | Rolling averages help summarize recent local trend without relying on one point. |
| Rolling volatility | Local dispersion over a recent window. | To capture changing uncertainty. | 24-hour RT price volatility. | `rolling().std()` | Rolling volatility helps describe changing market stress over time. |
| Naive baseline | Forecast using a very simple rule. | Always, before complex models. | Prior-day same-hour price. | direct lag comparison | I always benchmark against simple baselines before claiming improvement. |
| ARIMA | Uses past values, differencing, and error structure. | As a statistical benchmark. | Forecast smoother load patterns. | `statsmodels` if used | ARIMA is a structured univariate benchmark built from the series’ own history. |
| SARIMA | ARIMA with seasonality. | When cycles repeat. | Daily or weekly load seasonality. | `statsmodels` if used | SARIMA is ARIMA plus explicit seasonal structure. |
| Exponential smoothing | Weighted-history forecast with more emphasis on recent data. | For stable level, trend, or seasonality. | Load baseline. | `statsmodels` if used | Exponential smoothing is simple, fast, and often a good benchmark for seasonal load. |

## Tree-Based Models and Regime Thinking

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Decision tree | Splits the data into rule-based regions. | For simple nonlinear structure. | Price response above certain load thresholds. | `DecisionTreeRegressor` conceptually | Trees can capture threshold effects that linear models miss. |
| Random forest | Average of many trees. | For more stable nonlinear modeling. | Interactions among load, outages, and congestion. | `RandomForestRegressor()` | Random forest can capture nonlinear interactions, but I still benchmark it against simpler models. |
| Gradient boosting | Sequential tree ensemble. | When you need stronger nonlinear predictive power. | Complex market-driver interactions. | `GradientBoostingRegressor` conceptually | Boosting can be powerful, but I only use it if the added complexity is justified. |
| Markov chain | State-transition model. | To describe regime movement. | Normal to spike regime transitions. | `crosstab`-style transition matrix | A Markov-style approach is a simple way to describe how market regimes persist or change. |

## Validation and Metrics

| Method | Plain-English definition | When to use it | Power market example | Python function | Interview sentence |
| --- | --- | --- | --- | --- | --- |
| Chronological split | Train on earlier data, test on later data. | Always for time series. | Hourly RT forecast validation. | sort by time then split | I validate in time order because random splits can leak future structure. |
| Walk-forward validation | Repeated rolling or expanding backtests. | For stronger robustness checks. | Monthly refits on hourly data. | manual loop | Walk-forward validation shows whether performance holds across changing regimes. |
| Leakage check | Ensures features were available at forecast time. | Always. | Lag and rolling feature audit. | process discipline | Leakage control matters as much as model choice. |
| Bias | Average signed error. | To detect systematic over- or under-prediction. | Overcalling RT price. | mean of prediction minus actual | Bias tells me whether the model systematically leans high or low. |
| Regime-specific evaluation | Metrics by subset rather than only global average. | When stressed conditions matter. | High-load and spike-hour MAE. | subset then metric | I break out performance by regime because the most important hours are rarely average hours. |

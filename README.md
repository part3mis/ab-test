# Email A/B Test

I used this project to practice analyzing an A/B test. The data is from a store that split 64,000 customers at random: some got an email about men's products, some got one about women's products and some got nothing ([Hillstrom dataset](http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv)).

| | Visited | Bought | Spend per customer |
|---|---|---|---|
| No email | 10.6% | 0.57% | $0.65 |
| Men's email | 18.3% | 1.25% | $1.42 |
| Women's email | 15.1% | 0.88% | $1.08 |

Getting either email was better than getting nothing. I had guessed the women's email would do better, but the men's one did. It got more visits and more purchases. People who got it also spent a bit more, though I'm less sure about that part (p = 0.03, and I ran several tests).

![Lift from each email, by past purchases](lift.png)

If it were my store, I'd send the men's email. I only have two weeks of results, though, and no information on costs, so I can't say how much profit it makes.

## Who should get which email?

I split customers by what they had bought before. I did this after seeing the main results, so treat it as exploratory.

For people who had only bought men's items, the men's email worked much better. The women's email barely moved them. For people who had only bought women's items, the two did about the same. People who had bought both seemed to respond more to the men's email, but that group is small.

## Was the test big enough?

With about 21,000 customers per group, the test had an 80% chance of catching a lift (over no email) of about 1.04 points in visits, 0.25 points in purchases or $0.39 in spending, using a cutoff of 0.05 / 6. Smaller effects could easily be missed, especially in the smaller groups above.

## Running it

Save the data as `emails.csv` in this folder, then:

```
pip install pandas scipy statsmodels matplotlib
python explore.py
python analyze.py
python segments.py
python chart.py
python power.py
```

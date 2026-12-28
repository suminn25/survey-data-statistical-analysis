from files import ROOT
import csv
from random import Random


def main():
    rng = Random(17)
    with (ROOT/'data/survey.csv').open('w',encoding='utf8',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['experience','support','worry_score'])
        for _ in range(640):
            exp = rng.choice([0,1])
            support = int(rng.random() < (.76 if exp else .63))
            worry = round(rng.gauss(5+exp*.7-1.5*support,1.9))
            writer.writerow([exp,support if rng.random()>.05 else '',
                             min(10,max(0,worry)) if rng.random()>.08 else ''])


if __name__ == '__main__':
    main()

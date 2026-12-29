import datetime
import genetic
import unittest


class GuessPasswordTests(unittest.TestCase):
    genSet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!?. "

    def test_Hello_World(self):
        target = "Hello World!"
        self.guess_password(target)

    def guess_password(self, target):
        startTime = datetime.datetime.now()

        def fnGetFitness(genes):
            return get_fitness(genes, target)

        def fnDisplay(candidate): # For Chromosome Object
            display(candidate, startTime) # For Chromosome Object

        optimalFitness = len(target)
        best = genetic.getBest(fnGetFitness, len(target), optimalFitness, self.genSet, fnDisplay)

        self.assertEqual(best.Genes, target) # .Genes added for Chromosome Object
        
    def test_benchmark(self):
        genetic.Benchmark.run(self.test_Hello_World)


def display(candidate, startTime):
    timeD = datetime.datetime.now() - startTime
    print("{0}\t{1}\t{2}".format(candidate.Genes, candidate.Fitness, str(timeD))) # candidate. added for Chromosome Object


def get_fitness(genes, target):
    return sum(1 for expected, actual in zip(target, genes) if expected == actual)


if __name__ == '__main__' :
    unittest.main()
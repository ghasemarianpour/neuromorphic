import random
import statistics
import time
import sys


class Chromosome:
    Genes = None
    Fitness = None

    def __init__(self, genes, fitness):
        self.Genes = genes
        self.Fitness = fitness


def _generate_parent(lenght, genSet, get_fitness): # get_fitness added for Chromosome Object
    genes = []
    while len(genes) < lenght:
        sampleSize = min(lenght - len(genes), len(genSet))
        genes.extend(random.sample(genSet, sampleSize))
    genes = ''.join(genes) # For Chromosome Object
    fitness = get_fitness(genes) # For Chromosome Object
    return Chromosome(genes, fitness) # Chromosome Object


def _mutate(parent, genSet, get_fitness): # get_fitness added for Chromosome Object
    index = random.randrange(0 , len(parent.Genes)) # .Genes added for Chromosome Object
    childGenes = list(parent.Genes) # .Genes added for Chromosome Object
    newGene, alternate = random.sample(genSet, 2)
    childGenes[index] = alternate \
        if newGene == childGenes[index] \
        else newGene
    genes = ''.join(childGenes) # For Chromosome Object
    fitness = get_fitness(genes) # For Chromosome Object
    return Chromosome(genes, fitness) # Chromosome Object


def getBest(get_fitness, targetLen, optimalFitness, genSet, display):
    random.seed()
    bestParent = _generate_parent(targetLen, genSet, get_fitness) # get_fitness added for Chromosome Object
    display(bestParent)

    if bestParent.Fitness >= optimalFitness: # For Chromosome Object
        return bestParent

    while(True):
        child = _mutate(bestParent, genSet, get_fitness) # get_fitness added for Chromosome Object
        if bestParent.Fitness >= child.Fitness: # For Chromosome Object
            continue
        display(child)
        if child.Fitness >= optimalFitness: # For Chromosome Object
            return child
        bestParent = child

        
class Benchmark:
    @staticmethod
    def run(function):
        timings = []
        stdout = sys.stdout
        
        for i in range(100):
            sys.stdout = None
            startTime = time.time()
            function()
            seconds = time.time() - startTime
            sys.stdout = stdout
            timings.append(seconds)
            mean = statistics.mean(timings)
            if i < 10 or i % 10 == 9:
                print("{0} {1:3.2f} {2:3.2f}".format(1+i, mean, statistics.stdev(timings, mean) if i > 1 else 0))
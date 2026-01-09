#!/usr/bin/env python3
# Copyright (c) 2017-present, Facebook, Inc.
# All rights reserved.
#
# This source code is licensed under the license found in the
# LICENSE file in the root directory of this source tree.
#

import pandas as pd
from nltk.corpus import wordnet as wn
from tqdm import tqdm

try:
    wn.all_synsets
except LookupError:
    import nltk
    nltk.download('wordnet')

# make sure each edge is included only once
edges = set()

for synset in tqdm(wn.all_synsets(pos='n')):
    # transitive closure of hypernyms
    for hyper in synset.closure(lambda s: s.hypernyms()):
        edges.add((synset.name(), hyper.name()))

    # transitive closure for instances
    for instance in synset.instance_hyponyms():
        for hyper in instance.closure(lambda s: s.instance_hypernyms()):
            edges.add((instance.name(), hyper.name()))
            for h in hyper.closure(lambda s: s.hypernyms()):
                edges.add((instance.name(), h.name()))

nouns = pd.DataFrame(list(edges))

nouns.to_csv(
    'data/maxn/noun_closure.tsv',
    sep='\t',
    index=False,
    header=False
)

#!/usr/bin/env python3

import os

# ===== 設定 =====
data_prefix = 'noun_closure.tsv'
vocab_path = data_prefix + '.vocab'
vocab_jpn_path = data_prefix + '_jpn.vocab'

test_pos_path = data_prefix + '.test'
test_neg_path = data_prefix + '.test_neg'

out_test_pos_path = data_prefix + '.test_jpn'
out_test_neg_path = data_prefix + '.test_neg_jpn'
# =================


def load_japanese_ids(vocab_path, vocab_jpn_path):
    orig = {}
    with open(vocab_path, 'r') as f:
        for line in f:
            idx, syn = line.rstrip('\n').split('\t')
            orig[idx] = syn

    jpn_ids = set()
    with open(vocab_jpn_path, 'r') as f:
        for line in f:
            idx, label = line.rstrip('\n').split('\t')
            if label != orig[idx]:
                jpn_ids.add(idx)

    return jpn_ids


def filter_edges(in_path, out_path, valid_ids):
    kept = 0
    with open(in_path, 'r') as fin, open(out_path, 'w') as fout:
        for line in fin:
            u, v = line.rstrip('\n').split('\t')
            if u in valid_ids and v in valid_ids:
                fout.write(line)
                kept += 1
    return kept


if __name__ == '__main__':
    japanese_ids = load_japanese_ids(vocab_path, vocab_jpn_path)

    n_pos = filter_edges(test_pos_path, out_test_pos_path, japanese_ids)
    n_neg = filter_edges(test_neg_path, out_test_neg_path, japanese_ids)

    print('Japanese nodes:', len(japanese_ids))
    print('Filtered TEST pos edges:', n_pos)
    print('Filtered TEST neg edges:', n_neg)
    print('Saved:')
    print(' ', out_test_pos_path)
    print(' ', out_test_neg_path)

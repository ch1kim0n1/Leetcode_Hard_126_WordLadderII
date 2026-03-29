from collections import defaultdict

class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []

        layer = {beginWord}
        parents = defaultdict(set)
        found = False
        alphabet = 'abcdefghijklmnopqrstuvwxyz'

        while layer and not found:
            next_layer = set()
            for word in layer:
                if word in wordSet:
                    wordSet.remove(word)

            for word in layer:
                word_chars = list(word)
                for i in range(len(word_chars)):
                    original = word_chars[i]
                    for c in alphabet:
                        if c == original:
                            continue
                        word_chars[i] = c
                        nxt = ''.join(word_chars)
                        if nxt in wordSet:
                            next_layer.add(nxt)
                            parents[nxt].add(word)
                            if nxt == endWord:
                                found = True
                    word_chars[i] = original

            layer = next_layer

        if not found:
            return []

        res = []
        path = [endWord]

        def dfs(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for prev in parents[word]:
                path.append(prev)
                dfs(prev)
                path.pop()

        dfs(endWord)
        return res

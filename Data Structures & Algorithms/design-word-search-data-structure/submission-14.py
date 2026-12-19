class TrieNode:
    def __init__(self):
        self.dic = dict() # letter -> TrieNode
        self.word = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()


    def addWord(self, word: str) -> None:
        cur = self.root

        for l in word:
            if l not in cur.dic:
                cur.dic[l] = TrieNode()
            cur = cur.dic[l]
        
        cur.word = True


    def search(self, word: str) -> bool:

        def dfs(root, i):
            cur_node = root
            
            for j in range(i, len(word)):
                c = word[j]

                if c == ".":
                    for child in cur_node.dic.values():
                        if dfs(child, j + 1):
                            return True
                    return False
                else:
                    if c not in cur_node.dic:
                        return False
                    cur_node = cur_node.dic[c]
            
            return cur_node.word
        
        return dfs(self.root, 0)



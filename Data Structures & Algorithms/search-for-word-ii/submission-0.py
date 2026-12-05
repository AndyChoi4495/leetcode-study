class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def addWord(self, word: str) -> None:
        cur = self

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_word = True



class Solution:
        

    

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for w in words:
            root.addWord(w)

        Rows = len(board)
        Cols = len(board[0])

        res = set()
        visit = set()

        def dfs(r, c, node, word):
            if (r < 0 or c < 0 or r >= Rows or c >= Cols or (r,c) in visit or
            board[r][c] not in node.children):
                return
            
            visit.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.is_word:
                res.add(word)

            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)
            visit.remove((r,c))
        
        for r in range(Rows):
            for c in range(Cols):
                dfs(r, c, root, "")
        
        return list(res)


                
        
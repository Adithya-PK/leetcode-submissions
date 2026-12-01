class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        result = []

        dictionary.sort(key=len)

        for word in sentence.split():
            replaced = word

            for root in dictionary:
                if word.startswith(root):
                    replaced = root
                    break

            result.append(replaced)

        return " ".join(result)
class Solution(object):
    def discountPrices(self, sentence, discount):
        """
        :type sentence: str
        :type discount: int
        :rtype: str
        """
        words = sentence.split(" ")
        result = []
        multiplier = (100 - discount) / 100.0

        for word in words:
            if word.startswith("$") and word[1:].isdigit():
                val = int(word[1:])
                discounted_price = val * multiplier
                result.append("${:.2f}".format(discounted_price))
            else:
                result.append(word)

        return " ".join(result)
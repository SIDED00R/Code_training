class Solution:
	def addDigits(self, num: int) -> int:
		def change(num):
			str_num = str(num)
			total = 0
			for now_digit in str_num:
				total += int(now_digit)
			return total
		while len(str(num)) != 1:
			num = change(num)
		return num
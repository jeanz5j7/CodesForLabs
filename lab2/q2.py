
print("=== 简易购物小票生成器 ===")
print()

total_amount = 0

# 输入第一件商品信息
print("请输入第一件商品信息：")
name1 = input("商品名称：")
price1 = float(input("商品单价："))
quantity1 = int(input("购买数量："))
subtotal1 = price1 * quantity1
total_amount += subtotal1
print()

# 输入第二件商品信息
print("请输入第二件商品信息：")
name2 = input("商品名称：")
price2 = float(input("商品单价："))
quantity2 = int(input("购买数量："))
subtotal2 = price2 * quantity2
total_amount += subtotal2
print()

# 输入第三件商品信息
print("请输入第三件商品信息：")
name3 = input("商品名称：")
price3 = float(input("商品单价："))
quantity3 = int(input("购买数量："))
subtotal3 = price3 * quantity3
total_amount += subtotal3
print()

# 打印购物小票
print("=" * 50)
print(" " * 12 + "欢迎光临Python超市")
print("=" * 50)
print("商品名称        单价    数量    小计")
print("-" * 50)

# 打印每件商品信息
print(f"{name1:<8}    {price1:>5.2f}   {quantity1:>4}    {subtotal1:>6.2f}")
print(f"{name2:<8}    {price2:>5.2f}   {quantity2:>4}    {subtotal2:>6.2f}")
print(f"{name3:<8}    {price3:>5.2f}   {quantity3:>4}    {subtotal3:>6.2f}")

print("-" * 50)
print(f"总计：{' ' * 26}{total_amount:>6.2f}元")
print("=" * 50)
print(" " * 9 + "谢谢惠顾，欢迎再次光临！")


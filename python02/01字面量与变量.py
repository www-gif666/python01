# 1.字面量
# print("Hello World") #字符串
# print(12)
# print(True)
# print(False)
# print(None)
# #True=1  False=0
# print(12+True)


# 案例  在python中定义变量直接写变量名并赋值
# base=12
# incre=2
# print("第一个月的播放量：",base+incre)
# print("第二个月的播放量：",base+incre*2)

# 一次定义多个变量
# base,incre=12,2
# print("第一个月的播放量：",base+incre)
# print("第二个月的播放量：",base+incre*2)

# 2.判断数据什么类型
# print(type(12))
# print(type("www"))
# print(type(True))
# 判断变量什么类型
# a="ww"
# print(type(a))

# 3.判断数据是否是该类型 isinstance（数据，类型）返回True或者False（bool类型）
# b=12
# print(isinstance(b,int))   True
# print(isinstance(b,float)) False
# print(isinstance(b,str))   False

# 4.字符串的定义方式
# 方式一：‘’
# 方式二：“”
# 方式三：""" 多行字符串 """
# a='www'
# b="python"
# c="""
#     www
#     python
# """
# print(a)
# print(b)
# print(c)


# 5.转义字符 ： \‘  \“  \n换行  \t缩进（tab）
# a='i\'m very good '
# print(a)
# b="这是\"python\" "
# print(b)
# c='hello\nworld'
# print(c)
# d='hello \n\t world'
# print(d)
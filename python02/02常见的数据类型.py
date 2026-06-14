# 1.字符串的拼接
# 方法一：直接拼接 a='www' 'www'
# 方法二：+拼接
# name='涛哥'
# age=18
# course='软件工程'
# intersting='python'
# str(int) 可以将int整数类转成字符串
# print('我叫'+name+'，' +'今年'+str(age) +'专业是'+course+'，'+'爱好'+intersting)

# 格式化字符串
# 方法一："...%s.."%变量名
# '...%s..%s...' %(变量1，变量2)
# print('我叫%s今年%s岁了，专业是%s,爱好是%s'%(name,age,course,intersting))
# 方法二：f'...{变量1}...{变量2}'
# print(f'我叫{name},今年{age}岁了,专业是{course},爱好是{intersting}')
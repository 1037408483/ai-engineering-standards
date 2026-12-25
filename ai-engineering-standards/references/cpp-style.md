# C++ 编码与可靠性

## 语言与排版
- 默认 C++11（项目明确指定其他标准则遵从）。CMake 目标 CXX_STANDARD=11、CXX_STANDARD_REQUIRED=ON、CXX_EXTENSIONS=OFF；其他构建系统核实实际参数。禁止将 C++14/17/20 特性放进 C++11，如 std::make_unique、结构化绑定、std::filesystem；编译器扩展需明确批准。
- Allman：类、函数、条件、循环、命名空间的块大括号独立行；4 空格无 Tab；if/else/循环均带大括号，不压成一行。建议列宽 100；不易断行的字符串例外。初始化列表按格式器处理。
- Google 命名：类、结构体、枚举、函数 PascalCase（NameValidator、IsValid）；局部变量、参数、文件、命名空间 snake_case；类数据成员 trailing underscore（max_bytes_），结构体公开字段无尾下划线；常量与枚举值 kPascalCase；宏全大写下划线。Qt 例外见专项，保留外部 API/ABI 原名。
- 头文件自包含、include guard 唯一；声明定义分离；避免公共头 using namespace、宏污染、魔法数字、单位不明的隐式转换。UTF-8，保留仓库换行约定。

## 可靠性
- RAII、标准容器和值语义优先；unique_ptr 独占，shared_ptr 仅真正共享；非拥有引用指明寿命和可空性。避免裸拥有指针、重复释放、异常路径泄漏。析构、移动及资源回收明确。
- 对外部输入检查空值、范围、溢出、符号及宽度转换、缓冲区大小、单位、字节序；禁止未定义行为与盲目强制类型转换。未知格式不猜。资源申请前检查预算。
- 错误有稳定分类、真实根因；跨线程、C ABI、Qt 边界安全转换，异常政策遵从项目。不要因出错返回正常值。
- 共享数据需明确同步或不可变，注意竞态、回调生命周期、取消、释放；不得强制终止并释放仍在使用的资源。不要用高版本 modernize 自动重写 C++11。
- 参考 https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines 和 https://google.github.io/styleguide/cppguide.html 中适用规则。

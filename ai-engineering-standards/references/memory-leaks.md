# 内存泄漏与内存错误检测（C/C++ 发布必检）

功能通过或 RSS 未增长不是无泄漏证明。针对同一源码和明确编译器/架构，独立诊断构建执行实际测试，插桩不进入正式产品。覆盖正常退出、异常、取消、重复初始化/清理（循环打开关闭）和并发结束。记录用例数、循环数、工具版本、日志、退出码、是否真的执行泄漏检查；强杀不能算通过。

必须无未解决的本项目明确/间接内存泄漏和内存错误；可能泄漏、仍可达缓存及第三方/框架记录按调用栈评审，不能无理由全局抑制；审查例外记录原因。同步检查文件句柄、线程等资源。TSan 可用时单独构建，不与 ASan 混用，ASan/LSan 不证明线程安全。不能运行强制项标 BLOCKED，不写 PASS。

## Linux GCC/Clang

优先 ASan+UBSan，在支持平台启用 LSan。用项目已有开关；没有时，在明确允许的独立诊断构建配置，例如：

    cmake -S . -B build-sanitize -DCMAKE_BUILD_TYPE=Debug -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer -g" -DCMAKE_EXE_LINKER_FLAGS="-fsanitize=address,undefined" -DCMAKE_SHARED_LINKER_FLAGS="-fsanitize=address,undefined"
    cmake --build build-sanitize
    ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 LSAN_OPTIONS=exitcode=23 UBSAN_OPTIONS=halt_on_error=1 ctest --test-dir build-sanitize --output-on-failure

确认实际产品库及测试目标均插桩、正确链接，CTest 确实运行相关测试，检查完整日志及初始化错误/不支持提示。首次引入或换工具链时，隔离微型已知泄漏正控和无泄漏负控，验证检测器工作。容器、ptrace、版本限制如实记录，失败不算通过。

替代/补充：Valgrind Memcheck 在单独未插桩 Debug 构建执行实际测试二进制，不能在 ASan 二进制上套 Memcheck。

    valgrind --leak-check=full --show-leak-kinds=all --errors-for-leak-kinds=definite,indirect,possible --error-exitcode=99 ./build-debug/path-to-test

## Windows / MSVC / Qt

Windows ASan 是否含泄漏功能取决于实际工具链，不能假定支持 Linux LSan。MSVC Debug CRT 可用 _CrtDumpMemoryLeaks、checkpoint/difference 在资源真正清理后检测；未解决泄漏应使测试失败而非仅打印告警。区分 CRT 可见分配与其他分配器/驱动/外部库；需要适用工具补充并明确范围。Linux 结果不替代 Windows。Qt GUI 关注窗口重复创建销毁、事件循环退出、异步任务取消、应用退出；框架缓存与业务对象泄漏按调用栈和对照区分。

记录：检测器、版本、源码/构建、实际插桩参数、目标及断言、正/负控（如适用）、日志、泄漏类别和未验证范围。capture_check.py 可记录命令日志，不自动证明插桩或零泄漏，仍审核实际证据。故障注入只使用隔离合成数据。

参考：
https://clang.llvm.org/docs/AddressSanitizer.html
https://clang.llvm.org/docs/LeakSanitizer.html
https://valgrind.org/docs/manual/mc-manual.html
https://learn.microsoft.com/en-us/visualstudio/debugger/finding-memory-leaks-using-the-crt-library

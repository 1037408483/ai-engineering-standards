# Qt 专项（Qt Widgets 优先）

界面设计及验收同时遵循 [工业界面设计](qt-industrial-ui.md)：专业、清晰、一致、可读，按实际运行与交互验证，不以默认控件拼接或功能可用替代视觉验收。

- UI/View → Controller/Presenter → Application/Domain，依赖单向；数据访问、平台和外部服务通过适配层。核心业务数据、权限、状态与 UI 分离，关键业务可脱离 GUI 单独测试；核心标准 C++ 类型，不暴露 QWidget、QString 或界面对象，Qt 转换位于适配层。现有工程逐步整改。
- MainWindow 负责界面组合、交互、展示；复杂窗口拆功能页面、对话框和模型。布局与样式资源集中，优先 Layout，避免固定坐标；支持缩放、高 DPI、中文、长文本及 Unicode 路径。QSS、图标、字体、色彩间距统一管理，不手改 uic/moc/rcc 生成文件。外部路径不硬编码。
- 自研类与常规方法用 Google 命名；Qt override 维持框架原名（closeEvent、data、rowCount）；信号 lowerCamelCase（taskFinished），Designer 控件语义名（startTaskButton），不出现 pushButton_12。
- 复杂树、表优先 Model/View、代理模型；小数据可用 QTreeWidget/QTableWidget。控件不是业务数据唯一存储；稳定 ID 对应原业务记录，排序筛选后不靠行号推断身份。正确通知模型变化，保持选择/同步状态。
- 优先类型安全函数指针 connect；跨线程采用合适的 queued connection，按目标 Qt 版本注册必要元类型。避免重复连接、循环通知、过期回调及危险的捕获生命周期；不滥用 BlockingQueuedConnection。
- 耗时工作不得阻塞 GUI 线程，不用 processEvents/忙等伪造异步；后台不得直接操作 Widgets/UI 归属模型。Worker + QThread、线程池按任务选择；启动、取消、结束、回收明确，事件循环被长任务阻塞时不能假定排队取消即时执行。
- QObject parent 所有权与智能指针不混用导致重复释放；非拥有引用明确生命周期，按线程归属及事件循环使用 deleteLater 或正确销毁流程。不要粗暴 terminate；取消请求不等于已退出。
- UI 状态由统一状态驱动：重复提交、任务失败、过期通知、关闭、切换数据、无数据、超时、取消和退出有可验证反馈。验证实际界面启动、缩放、中文、错误恢复、长任务响应、关闭退出；截图不是验收。
- Qt Test 验证信号与模型（目标版本支持时使用 QSignalSpy、QAbstractItemModelTester），核心关键业务无界面测试。目标平台实际运行交付包；跨编译不等于实测。
- Qt/编译器/OS/架构由项目配置；Qt 5.14.2 工程严守版本、C++11，不使用 Qt 6 专有 API 或擅自升级。原则参考 https://doc.qt.io/qt-6.8/threads-qobject.html 、https://doc.qt.io/qt-6.5/model-view-programming.html 、https://doc.qt.io/qt-6.10/qttest-index.html ，具体 API 核对目标 Qt 版本。

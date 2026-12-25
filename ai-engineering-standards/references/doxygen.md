# Doxygen 注释与文档

- 自研头/源文件、类/结构体、全部函数（构造、析构、公共/保护/私有和静态辅助函数）前置说明覆盖 100%；关键字段、常量及枚举值说明语义、单位、范围、不变量、生命周期。简单函数简明职责即可；公开复杂接口写完整契约。
- 文件 @file、@brief；类/结构体职责、使用方式、所有权、线程和生命周期；枚举及值、命名空间、模板、别名、宏按用途说明。成员可用 ///<。
- 公共函数 @brief、@param[in]/[out]/[in,out]、@return 或 @retval（有返回值时）；实际需要才加 @pre、@post、@note、@warning、@throws、@tparam、@details。说明单位、合法范围、空值、返回/错误、副作用、线程与资源所有权。void、构造/析构不硬塞 @return；无异常不编造 @throws。
- 声明处维护唯一主契约，定义处补必要实现说明。解释设计原因、关键边界与特殊处理，不逐行翻译代码；不复制标签，不堆无意义注释。
- 自研生产代码与自研全集有效纯注释率分别 ≥20%，公式有效纯注释行 /（有效纯注释行 + 代码行）×100%。混合行算代码，排除空行、装饰、第三方、生成文件。词法脚本是估算，不证明注释语义质量。历史代码记录基线，新增修改遵循规范，例外批准后记录。

## Allman 示例
    /**
     * @file name_validator.h
     * @brief 定义名称校验接口。
     */

    /**
     * @brief 名称校验器。
     * @details 按初始化时指定的最大长度校验。
     * @note 构造后配置不变，可由多个线程调用。
     */
    class NameValidator
    {
    public:
        /**
         * @brief 初始化名称校验器。
         * @param[in] max_bytes 最大允许字节数。
         * @pre max_bytes > 0。
         */
        explicit NameValidator(std::size_t max_bytes);

        /**
         * @brief 校验名称长度。
         * @param[in] name 待校验名称。
         * @retval true 非空且长度合法。
         * @retval false 空或超限。
         */
        bool IsValid(const std::string& name) const;

    private:
        std::size_t max_bytes_;  ///< 允许的最大名称字节数。
    };

Doxyfile 按实际路径和工具版本配置，EXTRACT_ALL=NO，启用未文档化及错误参数警告。内部可提取 private/static；公开文档排除私有实现、敏感信息、源码浏览。审核警告与源码覆盖，不能只凭生成成功或注释率宣称 100% 合格。离线 HTML 默认，PDF 需另核实生成依赖。

参考：https://www.doxygen.nl/manual/docblocks.html 、https://www.doxygen.nl/manual/commands.html 、https://www.doxygen.nl/manual/config.html

---
name: 9527-video-api
description: 按 9527CODE 官方接入文档为客户应用接入视频模型，实现任务提交、查询、下载及异常核对。
---

# 9527CODE 视频 API 接入

先读取完整文档 https://amoschina00-ai.github.io/9527-video-docs/llms-full.txt ，或下载 https://amoschina00-ai.github.io/9527-video-docs/9527-video-api.zip 获取自包含技能包与示例。文档站地址不能作为 API 根地址。

API 根地址通常为 https://9527.codes 。密钥从用户本地 VIDEO_API_KEY 环境变量读取，不把密钥写进聊天或文档。

统一流程为 POST /v1/videos → 保存 id → GET /v1/videos/{id} → GET /v1/videos/{id}/content，查询和下载同样鉴权。按文档选择模型的参数和素材角色，不互相套用不同模型的字段。

H3/H3-Max 与 Wan 3.0 支持文档中列出的原生路径。Seedance、HappyWan、MAGI、Kling 按本资料包的统一入口接入；官方格式字段不等于官方路径。

不要盲目重试创建请求。遇到 409、accepted_task_needs_review、retryable=false、submission_status=unknown 或 X-Should-Retry:false 时保存任务信息并停止重提。客户端超时不取消任务，恢复原 ID 查询。不要假设回调、取消、删除或通用幂等功能存在。

编写接入代码不等于授权收费生成。先做本地验证；真实请求按用户已授权范围执行。价格以本站模型广场和账号开通信息为准。

服务口径：视频及时下载、自行保存，不承诺固定保存天数或出片时长；工单一个工作日内首次回复；异常核对和退款期间反馈进展，不承诺固定完成时间。

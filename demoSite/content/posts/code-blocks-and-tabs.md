---
title: "代码块高亮、一键复制与多语言选项卡"
date: 2026-10-15T14:20:00+08:00
categories: ["Typography"]
tags: ["Code", "Tabs", "Hugo", "Go"]
series: "YearWeave Guide"
description: "演示 YearWeave 内置的语法高亮、右上角一键复制按钮以及多平台选项卡短代码。"
---

技术文章离不开清晰的代码片段。YearWeave 为每个代码块自动附加右上角**一键复制按钮**，并内置 `tabs` 短代码用于对比多平台命令或多语言实现。

## 多平台安装选项卡

下面使用内置 `tabs` 短代码展示不同系统的 Hugo 安装方式：

{{< tabs tabTotal="3" >}}
{{% tab tabName="macOS (Homebrew)" %}}
```bash
brew install hugo
hugo version
```
{{% /tab %}}
{{% tab tabName="Windows (Winget)" %}}
```powershell
winget install Hugo.Hugo.Extended
hugo version
```
{{% /tab %}}
{{% tab tabName="Linux (apt / tarball)" %}}
```bash
curl -LO https://github.com/gohugoio/hugo/releases/download/v0.114.0/hugo_extended_0.114.0_linux-amd64.tar.gz
tar -xzf hugo_extended_0.114.0_linux-amd64.tar.gz
sudo mv hugo /usr/local/bin/
```
{{% /tab %}}
{{< /tabs >}}

## Go 并发示例

```go
package main

import (
    "context"
    "fmt"
    "sync"
    "time"
)

func fetch(ctx context.Context, name string, wg *sync.WaitGroup) {
    defer wg.Done()
    select {
    case <-time.After(120 * time.Millisecond):
        fmt.Printf("[ok] fetched %s\n", name)
    case <-ctx.Done():
        fmt.Printf("[cancel] %s: %v\n", name, ctx.Err())
    }
}
```

## Python 静态检查脚本片段

```python
from pathlib import Path

def count_posts(content_dir: str) -> int:
    return sum(1 for p in Path(content_dir).rglob("*.md") if p.name != "_index.md")

if __name__ == "__main__":
    print(f"Total posts: {count_posts('content/posts')}")
```

## 复制图标的子路径兼容

复制按钮图标在主题样式中采用相对路径 `url("../icons/copy_content.svg")`，因此无论部署在根域名还是 `/hugo-theme-yearweave/` 项目子路径下都能稳定加载。

import Foundation
import WebKit
import AppKit

class Renderer: NSObject, WKNavigationDelegate {
    let webView: WKWebView
    let outputURL: URL
    let width: CGFloat

    init(htmlURL: URL, outputURL: URL, width: CGFloat) {
        self.outputURL = outputURL
        self.width = width
        let config = WKWebViewConfiguration()
        self.webView = WKWebView(frame: NSRect(x: 0, y: 0, width: width, height: 100), configuration: config)
        super.init()
        self.webView.navigationDelegate = self
        self.webView.setValue(false, forKey: "drawsBackground")
        let html = try! String(contentsOf: htmlURL, encoding: .utf8)
        self.webView.loadHTMLString(html, baseURL: htmlURL.deletingLastPathComponent())
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.15) {
            webView.evaluateJavaScript("Math.ceil(document.documentElement.scrollHeight)") { result, _ in
                let h = CGFloat((result as? NSNumber)?.doubleValue ?? 400)
                webView.frame = NSRect(x: 0, y: 0, width: self.width, height: h)
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.15) {
                    let snapConfig = WKSnapshotConfiguration()
                    snapConfig.rect = CGRect(x: 0, y: 0, width: self.width, height: h)
                    snapConfig.snapshotWidth = NSNumber(value: Double(self.width * 2))
                    webView.takeSnapshot(with: snapConfig) { image, error in
                        if let error = error {
                            fputs("Snapshot error: \(error)\n", stderr)
                            exit(1)
                        }
                        guard let image = image,
                              let tiff = image.tiffRepresentation,
                              let rep = NSBitmapImageRep(data: tiff),
                              let png = rep.representation(using: .png, properties: [:]) else {
                            fputs("Failed to encode PNG\n", stderr)
                            exit(1)
                        }
                        try! png.write(to: self.outputURL)
                        print("OK \(self.outputURL.lastPathComponent) \(rep.pixelsWide)x\(rep.pixelsHigh)")
                        exit(0)
                    }
                }
            }
        }
    }
}

let args = CommandLine.arguments
guard args.count >= 4 else {
    fputs("Usage: swift render_html_png.swift <in.html> <out.png> <width>\n", stderr)
    exit(1)
}
let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
let renderer = Renderer(
    htmlURL: URL(fileURLWithPath: args[1]),
    outputURL: URL(fileURLWithPath: args[2]),
    width: CGFloat(Double(args[3]) ?? 820)
)
_ = renderer
app.run()

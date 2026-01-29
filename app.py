import webview
import os
import sys

class Api:
    def __init__(self):
        self._main_window = None

    def open_popup(self, url):
        webview.create_window('Google Login', url, width=500, height=600, resizable=False)

    def minimize(self):
        self._main_window.minimize()

    def close(self):
        self._main_window.destroy()
        
api = Api()

user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

if __name__ == '__main__':
    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icon.ico')

    window = webview.create_window('AI Dungeon', 'https://play.aidungeon.com/', js_api=api, frameless=True, resizable=True, width=1600, height=900)
    api._main_window = window

    def on_loaded():
        window.evaluate_js("""
            window.open = function(url) {
                window.pywebview.api.open_popup(url);
                return {
                    close: function() {},
                    focus: function() {},
                    blur: function() {},
                    closed: false
                };
            };
        """)

        window.evaluate_js("""
            var style = document.createElement('style');
            style.innerHTML = `
                body, #root, #__next { 
                    padding-top: 30px !important; 
                }
                #custom-title-bar {
                    position: fixed; top: 0; left: 0; width: 100%; height: 30px;
                    background: rgba(14, 14, 14, 0.4); 
                    color: #9ca3af; 
                    display: flex; align-items: center;
                    justify-content: center; 
                    font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: 600;
                    z-index: 2147483647; user-select: none;
                    
                    border-bottom: none;
                }
                .window-controls { position: absolute; right: 0; top: 0; height: 100%; display: flex; }
                .control-btn { width: 45px; height: 100%; display: flex; justify-content: center; align-items: center; cursor: pointer; transition: 0.2s; }
                .control-btn:hover { background: #40444b; }
                .close-btn:hover { background: #ed4245; color: white; }
            `;
            document.head.appendChild(style);

            var bar = document.createElement('div');
            bar.id = 'custom-title-bar';
            bar.innerHTML = `
                <div class="pywebview-drag-region" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"></div>
                <div style="pointer-events: none; font-weight: bold;">AI Dungeon</div>
                <div class="window-controls">
                    <div class="control-btn" onclick="window.pywebview.api.minimize()">&#9472;</div>
                    <div class="control-btn close-btn" onclick="window.pywebview.api.close()">&#10005;</div>
                </div>
            `;
            document.body.prepend(bar);
            
            function fixNavbar() {
                var elements = document.querySelectorAll('div, header, nav');
                for (var i = 0; i < elements.length; i++) {
                    var el = elements[i];
                    if (el.id === 'custom-title-bar') continue;
                    
                    var style = window.getComputedStyle(el);
                    if (style.position === 'fixed' && style.top === '0px') {
                        el.style.top = '30px'; // Turunkan 30px
                    }
                }
            }
            
            setInterval(fixNavbar, 1000);
            fixNavbar();
        """)

    window.events.loaded += on_loaded

    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    storage_path = os.path.join(base_path, 'webview_data')
    icon_path = os.path.join(base_path, 'icon.ico')
    
    webview.start(user_agent=user_agent, private_mode=False, storage_path=storage_path, debug=False, icon=icon_path)
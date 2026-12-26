package fr.combatzone.essai;

import android.app.Activity;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayInputStream;
import java.io.IOException;

/** Full screen view of the game page. Everything is inside the app; internet only serves to play with a friend. */
public class Jeu extends Activity {
    private static final String HOME = "https://combatzone.local/";
    private WebView view;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            getWindow().getAttributes().layoutInDisplayCutoutMode =
                WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
        }

        view = new WebView(this);
        view.setBackgroundColor(Color.BLACK);
        WebSettings settings = view.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setTextZoom(100);
        view.setWebViewClient(new Page());
        setContentView(view);
        view.loadUrl(HOME);
    }

    @Override
    public void onWindowFocusChanged(boolean focused) {
        super.onWindowFocusChanged(focused);
        if (focused) {
            view.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    /** Back pauses the game first; in the menu it asks: back to the menu, or leave. */
    @Override
    public void onBackPressed() {
        view.evaluateJavascript("window.czBack?czBack():false", paused -> {
            if (!"true".equals(paused)) {
                finish();
            }
        });
    }

    @Override
    protected void onPause() {
        super.onPause();
        view.evaluateJavascript("window.czPause&&czPause()", null);
        view.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        view.onResume();
    }

    @Override
    protected void onDestroy() {
        view.destroy();
        super.onDestroy();
    }

    /** Serves the files of the game from inside the app. */
    private class Page extends WebViewClient {
        /** The button "quit the game" of the page. */
        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest request) {
            if (request.getUrl().toString().equals(HOME + "quitter")) {
                finish();
                return true;
            }

            return false;
        }

        @Override
        public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest request) {
            String address = request.getUrl().toString();
            if (!address.startsWith(HOME)) {
                return null;
            }

            String name = address.substring(HOME.length());
            if (name.isEmpty()) {
                name = "index.html";
            }

            try {
                String kind = name.endsWith(".html") ? "text/html" : name.endsWith(".js") ? "text/javascript"
                    : name.endsWith(".json") ? "application/json" : "application/octet-stream";
                return new WebResourceResponse(kind, kind.startsWith("text") ? "utf-8" : null, getAssets().open("jeu/" + name));
            } catch (IOException e) {
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not found", null, new ByteArrayInputStream(new byte[0]));
            }
        }

        /** The page asked for more memory than the phone has: start it again instead of closing the app. */
        @Override
        public boolean onRenderProcessGone(WebView v, android.webkit.RenderProcessGoneDetail detail) {
            recreate();
            return true;
        }
    }
}

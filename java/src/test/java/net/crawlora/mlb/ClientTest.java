package net.crawlora.mlb;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(66, Client.OPERATION_IDS.size());
        assertEquals(List.of("mlb-discovery", "mlb-editorial-feed", "mlb-game", "mlb-game-boxscore", "mlb-game-play-by-play", "mlb-league-leaders", "mlb-league-stats", "mlb-player", "mlb-player-stats", "mlb-prospect-rankings", "mlb-prospect-stats", "mlb-schedule", "mlb-search", "mlb-standings", "mlb-statcast", "mlb-statcast-abs-challenges", "mlb-statcast-active-spin", "mlb-statcast-arm-angle", "mlb-statcast-arm-strength", "mlb-statcast-arm-strength-player", "mlb-statcast-arm-value", "mlb-statcast-arm-value-details", "mlb-statcast-baserunning", "mlb-statcast-bat-tracking", "mlb-statcast-batted-ball", "mlb-statcast-birthday-index", "mlb-statcast-catcher-blocking", "mlb-statcast-catcher-blocking-details", "mlb-statcast-catcher-framing", "mlb-statcast-catcher-framing-details", "mlb-statcast-catcher-pop-time", "mlb-statcast-catcher-stance", "mlb-statcast-catcher-throwing", "mlb-statcast-catcher-throwing-details", "mlb-statcast-expected", "mlb-statcast-fielding-run-value", "mlb-statcast-first-base-receiving", "mlb-statcast-first-base-receiving-details", "mlb-statcast-home-runs", "mlb-statcast-home-runs-details", "mlb-statcast-oaa", "mlb-statcast-park-factors", "mlb-statcast-percentile", "mlb-statcast-pitch-arsenal", "mlb-statcast-pitch-arsenal-details", "mlb-statcast-pitch-arsenals", "mlb-statcast-pitch-movement", "mlb-statcast-pitch-tempo", "mlb-statcast-pitch-tempo-player", "mlb-statcast-pitch-timer", "mlb-statcast-player-details", "mlb-statcast-rolling", "mlb-statcast-run-value", "mlb-statcast-running-game", "mlb-statcast-running-game-details", "mlb-statcast-sprint-speed", "mlb-statcast-sprint-speed-teams", "mlb-statcast-swing-path", "mlb-statcast-swing-timing", "mlb-statcast-swing-timing-details", "mlb-statcast-top-performers", "mlb-statcast-year-to-year", "mlb-team-roster", "mlb-team-stats", "mlb-teams", "mlb-transactions"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("mlb-editorial-feed", Map.ofEntries(Map.entry("slug", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            // This operation has no path parameters to encode.
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("editorialFeed", Map.class).invoke(client, Map.ofEntries(Map.entry("slug", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("mlb-discovery", Map.of()));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("mlb-editorial-feed", Map.ofEntries(Map.entry("slug", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("mlb-editorial-feed", Map.ofEntries(Map.entry("slug", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("mlb-editorial-feed", Map.ofEntries(Map.entry("slug", "sample"), Map.entry("language", "__invalid_java_test_enum__"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("mlb-editorial-feed", Map.ofEntries(Map.entry("slug", "value &/one"))));
    }
}

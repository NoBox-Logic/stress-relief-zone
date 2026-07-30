<?php
/**
 * Conexión a la base de datos (PDO) + utilidades comunes de la API.
 * Ajusta DB_HOST / DB_NAME / DB_USER / DB_PASS a tu entorno.
 */

define('DB_HOST', 'localhost');
define('DB_NAME', 'unitropico_repositorio');
define('DB_USER', 'root');
define('DB_PASS', '');
define('DB_CHARSET', 'utf8mb4');

// Carpeta física donde se guardan los archivos subidos
define('UPLOADS_DIR', __DIR__ . '/../uploads');
// Ruta relativa (desde la raíz del sitio, donde viven las páginas .html) que
// se guarda en la BD / se usa para servir el archivo
define('UPLOADS_URL_BASE', 'js/api/uploads');

if (!is_dir(UPLOADS_DIR)) {
    mkdir(UPLOADS_DIR, 0775, true);
}

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json; charset=utf-8');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

// El front usa credentials: 'include' (cookies de sesión).
// Deja la sesión lista por si luego validas login / creado_por.
session_start();

function db(): PDO {
    static $pdo = null;
    if ($pdo === null) {
        $dsn = 'mysql:host=' . DB_HOST . ';dbname=' . DB_NAME . ';charset=' . DB_CHARSET;
        try {
            $pdo = new PDO($dsn, DB_USER, DB_PASS, [
                PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
                PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
                PDO::ATTR_EMULATE_PREPARES => false,
            ]);
        } catch (PDOException $e) {
            responderJson(false, null, 'No se pudo conectar a la base de datos: ' . $e->getMessage(), 500);
        }
    }
    return $pdo;
}

function responderJson(bool $success, $data = null, ?string $message = null, int $httpCode = 200): void {
    http_response_code($httpCode);
    echo json_encode([
        'success' => $success,
        'data'    => $data,
        'message' => $message,
    ], JSON_UNESCAPED_UNICODE);
    exit;
}

/**
 * Busca una fila por "nombre" en una tabla de catálogo simple (id, nombre)
 * y la crea si no existe. Devuelve el id.
 */
function buscarOCrearPorNombre(PDO $pdo, string $tabla, string $nombre): ?int {
    $nombre = trim($nombre);
    if ($nombre === '') return null;

    $stmt = $pdo->prepare("SELECT id FROM `$tabla` WHERE nombre = :nombre LIMIT 1");
    $stmt->execute(['nombre' => $nombre]);
    $fila = $stmt->fetch();
    if ($fila) return (int)$fila['id'];

    $stmt = $pdo->prepare("INSERT INTO `$tabla` (nombre) VALUES (:nombre)");
    $stmt->execute(['nombre' => $nombre]);
    return (int)$pdo->lastInsertId();
}

/**
 * Busca una persona por documento (si viene) o por correo o por nombre,
 * y la crea si no existe. Devuelve el id.
 */
function buscarOCrearPersona(PDO $pdo, string $nombre, ?string $documento = null, ?string $correo = null): ?int {
    $nombre = trim($nombre);
    if ($nombre === '') return null;
    $documento = $documento !== null ? trim($documento) : null;
    $correo = $correo !== null ? trim($correo) : null;

    if (!empty($documento)) {
        $stmt = $pdo->prepare("SELECT id FROM personas WHERE numero_documento = :doc LIMIT 1");
        $stmt->execute(['doc' => $documento]);
        $fila = $stmt->fetch();
        if ($fila) return (int)$fila['id'];
    } elseif (!empty($correo)) {
        $stmt = $pdo->prepare("SELECT id FROM personas WHERE correo = :correo LIMIT 1");
        $stmt->execute(['correo' => $correo]);
        $fila = $stmt->fetch();
        if ($fila) return (int)$fila['id'];
    } else {
        $stmt = $pdo->prepare("SELECT id FROM personas WHERE nombre_completo = :nombre LIMIT 1");
        $stmt->execute(['nombre' => $nombre]);
        $fila = $stmt->fetch();
        if ($fila) return (int)$fila['id'];
    }

    $stmt = $pdo->prepare(
        "INSERT INTO personas (nombre_completo, correo, numero_documento) VALUES (:nombre, :correo, :doc)"
    );
    $stmt->execute([
        'nombre' => $nombre,
        'correo' => ($correo !== null && $correo !== '') ? $correo : null,
        'doc'    => ($documento !== null && $documento !== '') ? $documento : null,
    ]);
    return (int)$pdo->lastInsertId();
}

/**
 * Mueve un archivo subido ($_FILES[...]) a UPLOADS_DIR y devuelve
 * [nombre_archivo, ruta_archivo, tamano_bytes] o null si falla.
 */


    function guardarArchivoSubido(array $archivo): ?array {
    if (!isset($archivo['error']) || $archivo['error'] !== UPLOAD_ERR_OK) {
        return null;
    }

    $nombreOriginal = basename($archivo['name']);
    $extension = pathinfo($nombreOriginal, PATHINFO_EXTENSION);
    $nombreUnico = bin2hex(random_bytes(8)) . ($extension ? ".$extension" : '');
    $rutaDestino = UPLOADS_DIR . '/' . $nombreUnico;

    if (!move_uploaded_file($archivo['tmp_name'], $rutaDestino)) {
        return null;
    }

    return [
        'nombre_archivo' => $nombreOriginal,
        'ruta_archivo'   => UPLOADS_URL_BASE . '/' . $nombreUnico,
        'tamano_bytes'   => (int)$archivo['size'],
    ];
}
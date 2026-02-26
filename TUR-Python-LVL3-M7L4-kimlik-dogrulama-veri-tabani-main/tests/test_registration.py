import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Testlerden önce veri tabanını oluşturmak ve testlerden sonra temizlemek için kullanılan test düzeneği."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Test sırasında veri tabanı bağlantısı oluşturur ve testten sonra bağlantıyı kapatır."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Veri tabanı ve 'users' tablosunun oluşturulmasını test eder."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "'users' tablosu veri tabanında bulunmalıdır."

def test_add_new_user(setup_database, connection):
    """Yeni bir kullanıcının eklenmesini test eder."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Kullanıcı veri tabanına eklenmiş olmalıdır."

# İşte yazabileceğiniz bazı testler:
"""
Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme.
Başarılı kullanıcı doğrulamasını test etme.
Var olmayan bir kullanıcıyla doğrulama yapmayı test etme.
Yanlış şifreyle doğrulama yapmayı test etme.
Kullanıcı listesinin doğru şekilde görüntülenmesini test etme.
"""

import pytest
import sqlite3
import os
# registration klasöründeki fonksiyonları içe aktarıyoruz
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Testlerden önce veri tabanını oluşturur ve testlerden sonra temizler."""
    create_db()
    yield
    # Testler bittikten sonra dosyayı silmeye çalışır
    if os.path.exists('users.db'):
        try:
            os.remove('users.db')
        except PermissionError:
            pass

@pytest.fixture
def connection():
    """Test sırasında veri tabanı bağlantısı oluşturur ve testten sonra kapatır."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()

def test_add_duplicate_user(setup_database, connection):
    """Var olan bir kullanıcı adıyla tekrar kullanıcı eklemeye çalışmayı test eder."""
    # 1. İlk kullanıcıyı normal bir şekilde ekliyoruz
    username = "unique_user"
    add_user(username, "first@example.com", "password123")
    
    # 2. Aynı kullanıcı adıyla ikinci kez ekleme yapmaya çalışıyoruz
    # Not: registration.py içindeki add_user fonksiyonunun 
    # aynı isimde kullanıcı varsa False döndürdüğünü veya bir hata (Exception) 
    # fırlattığını varsayıyoruz.
    
    result = add_user(username, "second@example.com", "different_pass")
    
    # Doğrulama: İşlem başarısız olmalı (False dönmeli)
    assert result is False, "Aynı kullanıcı adıyla ikinci bir kayıt oluşturulmamalıdır."

    # Veri tabanında hala sadece 1 adet bu isimde kullanıcı olduğunu teyit edelim
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM users WHERE username=?", (username,))
    count = cursor.fetchone()[0]
    assert count == 1, f"Veri tabanında '{username}' isminden sadece 1 adet kayıt olmalı."

# Mevcut diğer testlerin (isteğe bağlı kalabilir)
def test_create_db(setup_database, connection):
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    assert cursor.fetchone() is not None
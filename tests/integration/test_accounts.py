def test_user_can_list_own_accounts(client, user1_headers):
    # Crea una cuenta para user1
    r = client.post("/api/accounts/", headers=user1_headers)
    assert r.status_code == 201

    # Lista sus cuentas
    r = client.get("/api/accounts/", headers=user1_headers)
    assert r.status_code == 200
    assert len(r.get_json()) == 1


def test_user_cannot_access_others_account(client, user1_headers, user2_headers):
    # user2 crea una cuenta
    r = client.post("/api/accounts/", headers=user2_headers)
    account_id_of_user2 = r.get_json()["id"]

    # user1 intenta acceder a la cuenta de user2 usando su propio token
    r = client.get(f"/api/accounts/{account_id_of_user2}", headers=user1_headers)
    
    # Debe fallar con 404 (no 403, para no revelar que existe)
    assert r.status_code == 404

def test_customer_cannot_access_admin_route(client, user1_headers):
    r = client.get("/api/admin/accounts", headers=user1_headers)
    assert r.status_code == 403


def test_admin_can_access_admin_route(client, admin_headers):
    r = client.get("/api/admin/accounts", headers=admin_headers)
    assert r.status_code == 200
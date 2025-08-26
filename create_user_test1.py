import sender_stand_request
import data

# Función para cambiar el valor del parámetro firstName en el cuerpo de la solicitud
def get_user_body(first_name):
    # Copiar el diccionario con el cuerpo de la solicitud desde el archivo de datos
    current_body = data.user_body.copy()
    # Se cambia el valor del parámetro firstName
    current_body["firstName"] = first_name
    # Se devuelve un nuevo diccionario con el valor firstName requerido
    return current_body

    # Función de prueba positiva
def positive_assert(first_name):
        # El cuerpo de la solicitud actualizada se guarda en la variable user_body
        user_body = get_user_body(first_name)
        # El resultado de la solicitud para crear un/a nuevo/a usuario/a se guarda en la variable user_response
        user_response = sender_stand_request.post_new_user(user_body)
        # Comprueba si el código de estado es 201
        assert user_response.status_code == 201
        # Comprueba que el campo authToken está en la respuesta y contiene un valor
        assert user_response.json()["authToken"] != ""
        # El resultado de la solicitud de recepción de datos de la tabla "user_model" se guarda en la variable "users_table_response"
        users_table_response = sender_stand_request.get_users_table()
        # String que debe estar en el cuerpo de respuesta
        str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
                   + user_body["address"] + ",,," + user_response.json()["authToken"]
        # Comprueba si el usuario o usuaria existe y es único/a
        assert users_table_response.text.count(str_user) == 1

def negative_assert_symbol(first_name):
    # El cuerpo de la solicitud actualizada se guarda en la variable user_body
    user_body = get_user_body(first_name)
    # El resultado de la solicitud para crear un/a nuevo/a usuario/a se guarda en la variable user_response
    user_response = sender_stand_request.post_new_user(user_body)
   #Se pone el letrero que menciona en la guia del sprint 7
    message_response = "Has introducido un nombre de usuario no válido. El nombre solo puede contener letras del alfabeto latino, la longitud debe ser de 2 a 15 caracteres."
    # Comprueba si el código de estado es 400
    assert user_response.status_code == 400
    # Comprueba que el campo authToken está en la respuesta y contiene un valor
    assert user_response.json()["code"] == 400
    assert user_response.json()["message"] == message_response

def test_create_user_2_letter_in_first_name_get_success_response():
     positive_assert("Aa")

def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Aaaaaaaaaaaaaaa")

def test_create_user_1_letter_in_first_name_get_success_response():
    negative_assert_symbol("A")

def test_create_user_16_letter_in_first_name_get_success_response():
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")

def test_create_user_blank_space_between_letter_in_first_name_get_success_response():
    negative_assert_symbol("Ol ga")
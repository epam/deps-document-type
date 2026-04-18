def test_attach_parsing_plugin_new(application, test_name, test_tenant):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    test_output = application.attach_parsing_plugin(test_name.name, test_tenant.id)

    assert expected_command_channel == test_output.command_channel


def test_attach_parsing_plugin_existed(
    application,
    fake_document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
    test_parsing_plugin,
):
    test_document_type.parsing_plugin = test_parsing_plugin
    fake_document_type_repository.save(test_document_type)

    test_output = application.attach_parsing_plugin(test_name.name, test_tenant.id)

    assert test_parsing_plugin == test_output

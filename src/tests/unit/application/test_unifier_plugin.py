def test_attach_unifier_plugin_new(application, test_name, test_tenant):
    expected_command_channel = f"{test_name.name}-{test_tenant.id}"

    test_output = application.attach_unifier_plugin(test_name.name, test_tenant.id)

    assert expected_command_channel == test_output.command_channel


def test_attach_unifier_plugin_existed(
    application,
    fake_document_type_repository,
    test_name,
    test_tenant,
    test_document_type,
    test_unifier_plugin,
):
    test_document_type.unifier_plugin = test_unifier_plugin
    fake_document_type_repository.save(test_document_type)

    test_output = application.attach_unifier_plugin(test_name.name, test_tenant.id)

    assert test_unifier_plugin == test_output

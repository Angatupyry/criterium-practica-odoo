env["res.users"].create({
    "name": "Juan (tecnico)",
    "login": "tecnico",
    "password": "tecnico",
    "groups_id": [(6, 0, [env.ref("base.group_user").id])],
})
env.cr.commit()
print("Usuario creado: tecnico / tecnico")

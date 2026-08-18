/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_cat.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/10 22:15:34 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/10 23:33:02 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <libgen.h>
#include <string.h>

void print_error(char *file)
{
    char *name;
    char *msg;
    int i;

    i = 0;
    name = basename(file);
    msg = strerror(errno);
    write (2, "ft_cat: ", 8);
    while (name[i])
    {
        write (2, &name[i], 1);
        i++;
    }
    write (2, ": ", 2);
    i = 0;
    while (msg[i])
        write (2, &msg[i++], 1);
    write (2, "\n", 1);
}

int main(int argc, char **argv)
{
    int fd;
    int i;
    char buffer[4096];
    int ret;
    
    i = 1;
    if (argc <= 1)
    {
        write(2, "File name missing.\n", 19);
        return 1;
    }
    while (i < argc)
    {
        fd = open(argv[i], O_RDONLY);
        if (fd == -1)
        {
            print_error(argv[i]);
            i++;
            continue;
        }
        while ((ret = read(fd, buffer, 4096)) > 0)
            write (1, buffer, ret);
        close(fd);
        i++;
    }
    return 0;
}

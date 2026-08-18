/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_push_strs.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 20:44:55 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 00:51:23 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

int ft_strlen(char *str)
{
    int i;

    i = 0;
    while (str[i])
        i++;
    return i;
}

void	ft_putstr(char *str)
{
    int i;

    i = 0;
	while (str[i])
    {
        write(1, &str[i], 1);
        i++;
    }
}

t_list *ft_create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_list_push_back(t_list **begin_list, void *data)
{
    if (!*begin_list)
    {
        *begin_list = ft_create_elem(data);
        return;
    }
    t_list *current = *begin_list;
    t_list *new_node = ft_create_elem(data);
    while(current->next != NULL)
        current = current->next;
    current->next = new_node;
    new_node->next = NULL;
}

t_list *ft_list_push_strs(int size, char **strs)
{
    int i;

    i = size - 1;
    t_list *node = NULL;
    
    while (i >= 0)
    {
        ft_list_push_back(&node, strs[i]);
        i--;
    }
    return node;
}

int main(void)
{
    char *str;
    char *strs[3] = {"bonjour", "maitre", "sylvain"};
    
    t_list *current = ft_list_push_strs(3, strs);
    while (current != NULL)
    {
        str = current->data;
        ft_putstr(str);
        write (1, "\n", 1);
        current = current->next;
    }
    return 0;
}

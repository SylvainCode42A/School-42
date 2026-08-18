/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_foreach_if.c                               :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/14 14:05:16 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/14 14:47:36 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void ft_putstr(void *data)
{
    int i;

    i = 0;
    char *str = (char *)data;
    while (str[i])
        write (1, &str[i++], 1);
    write (1, "\n", 1);
}

int	ft_strcmp(void *s1, void *s2)
{
	int	i;
    char *str1;
    char *str2;

	i = 0;
    str1 = (char *)s1;
    str2 = (char *)s2;
	while (str1[i] != '\0' && str2[i] != '\0')
	{
		if (!(str1[i] == str2[i]))
		{
			return (str1[i] - str2[i]);
		}
		i++;
	}
	return (str1[i] - str2[i]);
}

t_list *creat_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

void ft_list_foreach_if(t_list *begin_list, void (*f)(void *), void *data_ref, int (*cmp)(void *, void *))
{
    t_list *current = begin_list;
    while (current != NULL)
    {
        if (!cmp(current->data, data_ref))
            f(current->data);
        current = current->next;
    }
}

int main (void)
{
    char *strs[3] = {"chat", "chien", "niktamer"};
    char *ref = "chien";
    t_list *node1 = creat_elem(strs[0]);
    t_list *node2 = creat_elem(strs[1]);
    t_list *node3 = creat_elem(strs[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    ft_list_foreach_if(node1, ft_putstr, ref, ft_strcmp);

    return 0;
}
